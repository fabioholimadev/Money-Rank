"""Compara as rotas da fase 5 (períodos do professor, modo de teste e diagnóstico).

As duas APIs precisam estar em modo de teste no mesmo banco do emulador (veja
compare_phase2.py). Uso:

    python scripts/compare_phase5.py

Cada API recebe um professor novo, que percorre o modo de teste (inclusive a
atividade de oficina em modo de teste), o diagnóstico e o ciclo de vida de um
período regular: criar, editar, mudar de status, encerrar e apagar. As janelas
dos períodos ficam em anos distantes (2200+ e 2300+) para as duas execuções
não colidirem na regra de sobreposição. IDs, datas e UIDs viram marcadores.
"""
import json
import os
import secrets
import sys
from pathlib import Path

import psycopg

sys.path.insert(0, str(Path(__file__).resolve().parent))

from compare_phase3 import Placeholders, call  # noqa: E402
from compare_phase4 import feedback_shape, session_shape  # noqa: E402

NODE = os.environ.get('NODE_API', 'http://127.0.0.1:8081')
DJANGO = os.environ.get('DJANGO_API', 'http://127.0.0.1:8001')
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')

# Diferenças conhecidas e documentadas em docs/MIGRACAO_DJANGO_POWER_BI.md.
KNOWN_DIFFERENCES = {
    # O SQL Connect embrulha _executeReturningFirst numa CTE e o PostgreSQL
    # recusa um WITH com alteração dentro de outro WITH: a exclusão sempre
    # falha na API Node. O Django roda o mesmo SQL sem embrulhar.
    'período apagar agendado': 'defeito anterior de DeleteTeacherCompetitionPeriod na API Node',
    'período apagar encerrado': 'defeito anterior de DeleteTeacherCompetitionPeriod na API Node',
}


def diagnostics_shape(payload):
    if not isinstance(payload, dict) or 'database' not in payload:
        return payload
    database = dict(payload['database'])
    database.pop('lastSuccessAt', None)
    database.pop('lastFailure', None)
    return {'database': database, 'renderKeys': sorted(set(payload['render']) & {'apiCommit', 'serviceId', 'frontendOrigin', 'apiUrl', 'nodeVersion', 'buildVersion'})}


def flow(base, conn, run, year):
    teacher = {'uid': f'p5-prof-{run}', 'email': f'p5-prof-{run}@teste.local'}
    student = {'uid': f'p5-aluno-{run}', 'email': f'p5-aluno-{run}@teste.local'}
    marks = Placeholders({
        teacher['uid']: '<teacher>', teacher['email']: '<teacher-email>',
        student['uid']: '<student>', student['email']: '<student-email>',
    })
    call(base, 'PUT', '/api/me/profile', teacher, {'preferredName': 'Prof P5', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_PROFESSORA'})
    call(base, 'PUT', '/api/me/profile', student, {'preferredName': 'Aluna P5', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_MEDICA'})
    conn.execute("UPDATE users SET role = 'TEACHER' WHERE firebase_uid = %s", (teacher['uid'],))
    steps = []

    def step(label, method, path, body=None, who=teacher, transform=None):
        status, payload = call(base, method, path, who, body)
        steps.append((label, status, transform(payload) if transform else payload))
        return status, payload

    # Modo de teste.
    step('teste: sem execução', 'GET', '/api/teacher/test-mode')
    step('teste: aluno não pode', 'POST', '/api/teacher/test-mode/start', {}, who=student)
    step('teste: duração curta', 'POST', '/api/teacher/test-mode/start', {'durationMinutes': 3})
    step('teste: duração texto', 'POST', '/api/teacher/test-mode/start', {'durationMinutes': '12x'})
    step('teste: encerrar sem execução', 'POST', '/api/teacher/test-mode/end', {})
    step('teste: limpar sem execução', 'DELETE', '/api/teacher/test-mode/data')
    step('teste: oficina sem execução', 'POST', '/api/teacher/test-mode/workshop/activities/quiz/sessions', {})
    step('teste: ativar', 'POST', '/api/teacher/test-mode/start', {'durationMinutes': '30'})
    step('teste: ativar de novo', 'POST', '/api/teacher/test-mode/start', {})
    step('teste: consultar', 'GET', '/api/teacher/test-mode')
    status, started = step('teste: oficina iniciar', 'POST', '/api/teacher/test-mode/workshop/activities/completar-frases/sessions', {}, transform=session_shape)
    session_id = (started or {}).get('sessionId')
    step('teste: oficina atividade inválida', 'POST', '/api/teacher/test-mode/workshop/activities/nada/sessions', {})
    step('teste: oficina sessão inválida', 'POST', '/api/teacher/test-mode/workshop/activities/sessions/abc/submit', {'answers': []})
    if session_id:
        key = conn.execute('SELECT answer_key FROM activity_sessions WHERE id = %s', (session_id,)).fetchone()[0]
        answers = [{'itemId': a['itemId'], 'answerIndex': a['correctIndex'] if i % 2 else a['correctIndex'] + 1} for i, a in enumerate(key['answers'])]
        step('teste: oficina enviar', 'POST', f'/api/teacher/test-mode/workshop/activities/sessions/{session_id}/submit',
             {'answers': answers}, transform=feedback_shape)
        step('teste: oficina repetir', 'POST', f'/api/teacher/test-mode/workshop/activities/sessions/{session_id}/submit', {'answers': []})
    step('teste: consultar com sessão', 'GET', '/api/teacher/test-mode')
    step('teste: limpar ativa', 'DELETE', '/api/teacher/test-mode/data')
    step('teste: encerrar', 'POST', '/api/teacher/test-mode/end', {})
    step('teste: encerrar de novo', 'POST', '/api/teacher/test-mode/end', {})
    step('teste: limpar', 'DELETE', '/api/teacher/test-mode/data')
    step('teste: limpar de novo', 'DELETE', '/api/teacher/test-mode/data')

    # Diagnóstico.
    step('diagnóstico', 'GET', '/api/teacher/diagnostics', transform=diagnostics_shape)
    step('diagnóstico aluno', 'GET', '/api/teacher/diagnostics', who=student)

    # Períodos.
    window = {'startsAt': f'{year}-03-01T10:00:00.000Z', 'endsAt': f'{year}-03-01T12:00:00.000Z'}
    later = {'startsAt': f'{year}-04-01T10:00:00Z', 'endsAt': f'{year}-04-01T13:30:00.123456Z'}
    step('ação desconhecida', 'POST', '/api/actions/nada', {})
    step('período aluno não pode', 'POST', '/api/actions/teacher-period-create', {'name': 'Período', **window}, who=student)
    step('período status inicial inválido', 'POST', '/api/actions/teacher-period-create', {'name': 'Período', 'status': 'ACTIVE', **window})
    step('período nome curto', 'POST', '/api/actions/teacher-period-create', {'name': ' a ', **window})
    step('período data inválida', 'POST', '/api/actions/teacher-period-create', {'name': 'Período X', 'startsAt': 'ontem', 'endsAt': window['endsAt']})
    step('período fim antes do início', 'POST', '/api/actions/teacher-period-create', {'name': 'Período X', 'startsAt': window['endsAt'], 'endsAt': window['startsAt']})
    status, created = step('período criar', 'POST', '/api/actions/teacher-period-create', {'name': '  Período   P5 ', 'status': 'scheduled', **window})
    period_id = (created or {}).get('id', '')
    step('período sobreposto', 'POST', '/api/actions/teacher-period-create', {'name': 'Período P5 b', **window})
    step('período editar', 'POST', '/api/actions/teacher-period-update', {'periodId': period_id.replace('-', '').upper(), 'name': 'Período P5 editado', **later})
    step('período editar id inválido', 'POST', '/api/actions/teacher-period-update', {'periodId': 'x', 'name': 'Período', **later})
    step('período status inválido', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'FIM'})
    step('período para rascunho', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'draft'})
    step('período ativar fora da janela', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'ACTIVE'})
    step('período agendar', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'SCHEDULED'})
    step('período apagar agendado', 'POST', '/api/actions/teacher-period-delete', {'periodId': period_id})
    step('período encerrar', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'CLOSED'})
    step('período reabrir encerrado', 'POST', '/api/actions/teacher-period-status', {'periodId': period_id, 'status': 'DRAFT'})
    step('período editar encerrado', 'POST', '/api/actions/teacher-period-update', {'periodId': period_id, 'name': 'Período P5', **later})
    step('lista de períodos', 'GET', '/api/teacher/periods?limit=50',
         transform=lambda body: [p for p in (body or {}).get('periods', []) if p.get('id') == period_id])
    step('período apagar encerrado', 'POST', '/api/actions/teacher-period-delete', {'periodId': period_id})
    step('período apagar id inválido', 'POST', '/api/actions/teacher-period-delete', {'periodId': ''})
    return [(label, status, marks(payload)) for label, status, payload in steps], period_id


def main():
    ok = True
    with psycopg.connect(DATABASE_URL, autocommit=True, prepare_threshold=None) as conn:
        node_steps, node_period = flow(NODE, conn, 'n' + secrets.token_hex(3), 2200 + secrets.randbelow(90))
        django_steps, django_period = flow(DJANGO, conn, 'd' + secrets.token_hex(3), 2300 + secrets.randbelow(90))
        # O período que a API Node não conseguiu apagar fica encerrado; remove pelo Django.
        for period_id in (node_period, django_period):
            if period_id:
                conn.execute("DELETE FROM competition_periods WHERE id = %s AND status = 'CLOSED' AND name LIKE 'Período P5%%'", (period_id,))
    for (label, n_status, n_body), (_, d_status, d_body) in zip(node_steps, django_steps):
        same = n_status == d_status and n_body == d_body
        if not same and label in KNOWN_DIFFERENCES:
            print(f'DIFF {label} [{n_status}/{d_status}] (esperada: {KNOWN_DIFFERENCES[label]})')
            continue
        ok = ok and same
        print(('OK   ' if same else 'FAIL ') + f'{label} [{n_status}/{d_status}]')
        if not same:
            print('     node   ' + json.dumps(n_body, ensure_ascii=False, sort_keys=True)[:2500])
            print('     django ' + json.dumps(d_body, ensure_ascii=False, sort_keys=True)[:2500])
    print('RESULTADO:', 'equivalentes' if ok else 'diferenças encontradas')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
