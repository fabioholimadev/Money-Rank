"""Compara as rotas de oficina (fase 3) entre a API Node e a API Django.

As duas APIs precisam estar em modo de teste, no mesmo banco do emulador
(veja compare_phase2.py). Uso:

    python scripts/compare_phase3.py <uid-professor>

1. Roda o mesmo fluxo em cada API: cria oficina independente, equipes, apaga
   equipe vazia, aluno consulta o código e entra, rankings, painel, lista de
   oficinas e erros de validação. IDs, códigos e datas gerados viram
   marcadores na ordem em que aparecem; o resto precisa ser idêntico.
2. Leitura cruzada: a oficina criada por uma API é lida pelas duas, e as
   respostas precisam ser idênticas (sem marcadores).
3. Encerra os períodos criados (pela rota de status da API Node).
"""
import json
import os
import re
import secrets
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

NODE = os.environ.get('NODE_API', 'http://127.0.0.1:8081')
DJANGO = os.environ.get('DJANGO_API', 'http://127.0.0.1:8001')
VOLATILE = {'requestId', 'diagnosticCode'}
UUID = re.compile(r'^[0-9a-f]{8}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{4}-?[0-9a-f]{12}$', re.I)
CODE = re.compile(r'^\d{8}$')
STAMP = re.compile(r'^\d{4}-\d{2}-\d{2}T[\d:.]+(Z|[+-]\d{2}:\d{2})$')
KEY = re.compile(r'^[0-9a-f]{16}$')
JOIN_URL = re.compile(r'(equipe=)(\d{8})')


def call(base, method, path, who, body=None):
    request = urllib.request.Request(
        base + path,
        method=method,
        data=json.dumps(body).encode() if body is not None else None,
        headers={
            'content-type': 'application/json',
            'x-test-uid': who['uid'],
            'x-test-email': who['email'],
            'x-test-app-check': 'valid',
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, json.loads(response.read() or b'null')
    except urllib.error.HTTPError as error:
        return error.code, json.loads(error.read() or b'null')


class Placeholders:
    """Troca valores gerados por marcadores estáveis dentro de uma execução."""

    def __init__(self, known=None):
        self.values = dict(known or {})

    def mark(self, kind, value):
        key = value.replace('-', '').lower() if kind == 'uuid' else value
        if key not in self.values:
            self.values[key] = f'<{kind}{sum(1 for v in self.values.values() if v.startswith("<" + kind))}>'
        return self.values[key]

    def __call__(self, value, field=None):
        if isinstance(value, dict):
            return {k: self(v, k) for k, v in value.items() if k not in VOLATILE}
        if isinstance(value, list):
            return [self(item) for item in value]
        if not isinstance(value, str):
            return value
        if value in self.values:
            return self.values[value]
        if UUID.match(value):
            return self.mark('uuid', value)
        if CODE.match(value):
            return self.mark('code', value)
        if STAMP.match(value):
            return '<time>'
        if field == 'key' and KEY.match(value):
            return self.mark('key', value)
        if 'equipe=' in value:
            return JOIN_URL.sub(lambda m: m.group(1) + self.mark('code', m.group(2)), value)
        return value


def flow(base, teacher, run):
    student = {'uid': f'p3-aluno-{run}', 'email': f'p3-aluno-{run}@teste.local'}
    outsider = {'uid': f'p3-fora-{run}', 'email': f'p3-fora-{run}@teste.local'}
    marks = Placeholders({student['uid']: '<student>', student['email']: '<student-email>'})
    steps = []

    def step(label, method, path, who, body=None):
        status, payload = call(base, method, path, who, body)
        steps.append((label, status, payload))
        return status, payload

    ends = (datetime.now(timezone.utc) + timedelta(hours=2)).isoformat()
    _, created = step('oficina independente', 'POST', '/api/teacher/workshops/standalone', teacher,
                      {'name': f'Oficina P3 {run}', 'endsAt': ends})
    workshop = (created or {}).get('workshop') or {}
    event_id, period_id = workshop.get('id'), workshop.get('competitionPeriodId')
    step('oficina sem nome', 'POST', '/api/teacher/workshops/standalone', teacher, {'name': 'x', 'endsAt': ends})
    step('oficina no passado', 'POST', '/api/teacher/workshops/standalone', teacher,
         {'name': 'Oficina velha', 'endsAt': '2020-01-01T00:00:00Z'})
    _, team = step('equipe Ada', 'POST', f'/api/teacher/workshops/{event_id}/teams', teacher, {'name': '  Equipe   Ada '})
    _, empty = step('equipe vazia', 'POST', f'/api/teacher/workshops/{event_id}/teams', teacher, {'name': 'Equipe Vazia'})
    step('equipe nome curto', 'POST', f'/api/teacher/workshops/{event_id}/teams', teacher, {'name': 'A'})
    step('equipe id inválido', 'POST', '/api/teacher/workshops/abc/teams', teacher, {'name': 'Equipe'})
    step('listar equipes', 'GET', f'/api/teacher/workshops/{event_id}/teams', teacher)
    empty_id = (empty or {}).get('team', {}).get('id')
    step('apagar equipe vazia', 'DELETE', f'/api/teacher/workshops/{event_id}/teams/{empty_id}', teacher)
    step('apagar de novo', 'DELETE', f'/api/teacher/workshops/{event_id}/teams/{empty_id}', teacher)
    step('apagar id inválido', 'DELETE', f'/api/teacher/workshops/{event_id}/teams/abc', teacher)
    code = (team or {}).get('team', {}).get('joinCode', '')
    step('aluno consulta código', 'GET', f'/api/workshop/team?code={code[:4]}-{code[4:]}', student)
    step('código inválido', 'GET', '/api/workshop/team?code=123', student)
    step('código inexistente', 'GET', '/api/workshop/team?code=00000001', student)
    step('aluno sem oficina: contexto', 'GET', '/api/workshop/context', outsider)
    step('aluno sem oficina: ranking', 'GET', '/api/workshop/ranking', outsider)
    step('entrar sem nome completo', 'POST', '/api/workshop/join', student,
         {'fullName': 'Al', 'preferredName': 'Ana', 'className': '1A', 'joinCode': code, 'avatarId': 'CAPI_MEDICA'})
    step('entrar sem avatar', 'POST', '/api/workshop/join', student,
         {'fullName': 'Ana Lima', 'preferredName': 'Ana', 'className': '1A', 'joinCode': code})
    step('entrar código inexistente', 'POST', '/api/workshop/join', student,
         {'fullName': 'Ana Lima', 'preferredName': 'Ana', 'className': '1A', 'joinCode': '00000001', 'avatarId': 'CAPI_MEDICA'})
    step('entrar na equipe', 'POST', '/api/workshop/join', student,
         {'fullName': 'Ana  Lima', 'preferredName': 'Ana', 'className': '1º A', 'joinCode': code, 'avatarId': 'CAPI_MEDICA'})
    step('entrar de novo', 'POST', '/api/workshop/join', student,
         {'fullName': 'Ana Lima Souza', 'preferredName': 'Ana', 'className': '1º A', 'joinCode': code, 'avatarId': 'CAPI_MEDICA'})
    step('contexto do aluno', 'GET', '/api/workshop/context', student)
    step('ranking do aluno', 'GET', '/api/workshop/ranking', student)
    step('ranking do professor', 'GET', f'/api/teacher/workshops/{event_id}/ranking', teacher)
    step('painel do professor', 'GET', f'/api/teacher/workshops/{event_id}/dashboard', teacher)
    step('painel inexistente', 'GET', '/api/teacher/workshops/00000000-0000-4000-8000-000000000000/dashboard', teacher)
    step('painel como aluno', 'GET', f'/api/teacher/workshops/{event_id}/dashboard', student)
    step('renomear oficina', 'POST', '/api/teacher/workshops', teacher, {'name': f'Oficina P3 {run} (2)', 'competitionPeriodId': period_id})
    step('oficina período inválido', 'POST', '/api/teacher/workshops', teacher, {'name': 'Oficina', 'competitionPeriodId': 'x'})
    status, listing = call(base, 'GET', '/api/teacher/workshops', teacher)
    mine = [item for item in (listing or {}).get('workshops', []) if item.get('id') == event_id]
    steps.append(('lista de oficinas (esta)', status, mine))
    return [(label, status, marks(payload)) for label, status, payload in steps], event_id, period_id, student


def main():
    teacher_uid = sys.argv[1]
    teacher = {'uid': teacher_uid, 'email': f'{teacher_uid}@teste.local'}
    node_steps, node_event, node_period, node_student = flow(NODE, teacher, 'n' + secrets.token_hex(3))
    dj_steps, dj_event, dj_period, dj_student = flow(DJANGO, teacher, 'd' + secrets.token_hex(3))
    ok = True
    for (label, n_status, n_body), (_, d_status, d_body) in zip(node_steps, dj_steps):
        # O nome da oficina leva o identificador da execução.
        same = n_status == d_status and normalize_run(n_body) == normalize_run(d_body)
        ok = ok and same
        print(('OK   ' if same else 'FAIL ') + f'fluxo: {label} [{n_status}/{d_status}]')
        if not same:
            print('     node   ' + json.dumps(normalize_run(n_body), ensure_ascii=False, sort_keys=True)[:2500])
            print('     django ' + json.dumps(normalize_run(d_body), ensure_ascii=False, sort_keys=True)[:2500])

    for origin, event_id, student in (('node', node_event, node_student), ('django', dj_event, dj_student)):
        for label, path, who in (
            ('equipes', f'/api/teacher/workshops/{event_id}/teams', teacher),
            ('ranking', f'/api/teacher/workshops/{event_id}/ranking', teacher),
            ('painel', f'/api/teacher/workshops/{event_id}/dashboard', teacher),
            ('contexto', '/api/workshop/context', student),
            ('ranking aluno', '/api/workshop/ranking', student),
        ):
            n = call(NODE, 'GET', path, who)
            d = call(DJANGO, 'GET', path, who)
            same = n[0] == d[0] and strip(n[1]) == strip(d[1])
            ok = ok and same
            print(('OK   ' if same else 'FAIL ') + f'leitura cruzada ({origin}): {label} [{n[0]}]')
            if not same:
                print('     node   ' + json.dumps(strip(n[1]), ensure_ascii=False, sort_keys=True)[:2500])
                print('     django ' + json.dumps(strip(d[1]), ensure_ascii=False, sort_keys=True)[:2500])

    for period_id in (node_period, dj_period):
        if period_id:
            call(NODE, 'POST', '/api/actions/teacher-period-status', teacher, {'periodId': period_id, 'status': 'CLOSED'})
    print('RESULTADO:', 'equivalentes' if ok else 'diferenças encontradas')
    return 0 if ok else 1


RUN_NAME = re.compile(r'Oficina P3 [nd][0-9a-f]{6}')


def normalize_run(value):
    return json.loads(RUN_NAME.sub('Oficina P3 <run>', json.dumps(value, ensure_ascii=False)))


def strip(value):
    if isinstance(value, dict):
        return {k: strip(v) for k, v in value.items() if k not in VOLATILE}
    if isinstance(value, list):
        return [strip(item) for item in value]
    return value


if __name__ == '__main__':
    sys.exit(main())
