"""Compara as rotas da fase 4 (atividades, trilha e extrato) entre a API Node e a API Django.

As duas APIs precisam estar em modo de teste no mesmo banco do emulador (veja
compare_phase2.py). Uso:

    python scripts/compare_phase4.py <uid-professor>

O sorteio de itens é aleatório nas duas APIs, então:

- o início de sessão é comparado pela estrutura (campos, quantidade e
  dificuldade dos itens, ausência de gabarito na resposta);
- o resto é comparado exatamente. Para cada API, um aluno novo recebe as
  mesmas sessões, gravadas direto no banco com o motor Python e uma semente
  fixa (o motor é idêntico ao JS, veja test_engine_golden.py). Depois os dois
  alunos seguem o mesmo roteiro: trilha, envio certo e errado, repetição,
  missão da fase 3 etapa por etapa, erros, progresso, extrato e atividades da
  oficina. IDs, datas e UIDs viram marcadores antes da comparação.

No fim, as oficinas criadas são encerradas pela rota de status da API Node.
"""
import json
import os
import secrets
import sys
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path

import psycopg

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneyrank.settings')

from compare_phase3 import Placeholders, call  # noqa: E402

from core.engine import activity as engine  # noqa: E402

NODE = os.environ.get('NODE_API', 'http://127.0.0.1:8081')
DJANGO = os.environ.get('DJANGO_API', 'http://127.0.0.1:8001')
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')
# Diferenças conhecidas entre as APIs (nenhuma no momento). Em 29/11/2026 a
# comparação revelou que a API Node recusava o envio em modo de teste (UUID do
# testRunId sem hífens de um lado e com hífens do outro); corrigido nas duas.
KNOWN_DIFFERENCES = {}


def lcg(seed):
    state = seed

    def random():
        nonlocal state
        state = (1664525 * state + 1013904223) % 4294967296
        return state / 4294967296

    return random


def bank_items(conn, activity_id):
    rows = conn.execute(
        """
        SELECT row_to_json(item) FROM (
          SELECT activity_id AS "activityId", version, item_id AS "itemId", phase_number AS "phaseNumber",
                 item_type::text AS "itemType", character_id AS "characterId", difficulty::text AS difficulty,
                 stage, path_condition AS "pathCondition", public_payload AS "publicPayload",
                 secret_payload AS "secretPayload", source_id AS "sourceId", source_url AS "sourceUrl", tags,
                 active, review_status::text AS "reviewStatus", origin, content_hash AS "contentHash",
                 load_hash AS "loadHash"
          FROM pedagogical_items WHERE activity_id = %s AND active = TRUE
          ORDER BY difficulty, item_id
        ) AS item
        """,
        (activity_id,),
    ).fetchall()
    return [row[0] for row in rows]


def insert_session(conn, uid, phase, prepared):
    session_id = str(uuid.uuid4())
    answer_key = {
        **prepared['answerKey'],
        'runtime': {'competitionPeriodId': None, 'testRunId': None, 'accessSource': 'STANDARD_ACTIVITY'},
    }
    conn.execute(
        """
        INSERT INTO activity_sessions (id, user_uid, activity_id, phase_number, variant_id, content_version,
          public_payload, answer_key, status, is_test, expires_at, created_at, updated_at)
        VALUES (%s, %s, %s, %s, %s, %s, %s::jsonb, %s::jsonb, 'OPEN', FALSE, '9999-12-31T23:59:59.999Z',
          CURRENT_TIMESTAMP, CURRENT_TIMESTAMP)
        """,
        (session_id, uid, prepared['activityId'], phase, prepared['variantId'], prepared['contentVersion'],
         json.dumps(prepared['publicPayload']), json.dumps(answer_key)),
    )
    return session_id


def answers_for(phase, answer_key, mode):
    items = {item['itemId']: item for item in answer_key['items']}
    ids = answer_key['selectedItemIds']
    field = {1: 'questionId', 2: 'decisionId', 4: 'cardId'}[phase]

    def choice(item):
        if phase == 2:
            ranked = sorted(item['scores'].items(), key=lambda pair: pair[1])
            return ranked[-1][0] if mode == 'correct' else ranked[0][0]
        if mode == 'correct':
            return item['correctOptionId']
        return 'B' if item['correctOptionId'] == 'A' else 'A'

    return [{field: item_id, 'optionId': choice(items[item_id])} for item_id in ids]


def session_shape(payload):
    """Estrutura do início de sessão: o que não depende do sorteio."""
    if not isinstance(payload, dict) or 'sessionId' not in payload:
        return payload
    shape = {key: ('<value>' if key in {'sessionId', 'expiresAt', 'testRunId'} and payload[key] else payload[key])
             for key in ('sessionId', 'phaseNumber', 'activityId', 'contentVersion', 'expiresAt', 'testMode', 'testRunId')
             if key in payload}
    shape['keys'] = sorted(payload)
    for listing in ('questions', 'cards', 'items'):
        if listing in payload:
            shape[listing] = sorted(item.get('difficulty', '-') for item in payload[listing])
            shape[f'{listing}.keys'] = sorted({key for item in payload[listing] for key in item})
    if 'caseData' in payload:
        shape['decisions'] = sorted(item['difficulty'] for item in payload['caseData']['decisions'])
    if 'mission' in payload:
        shape['mission'] = sorted(payload['mission'])
    shape['answerKeyLeaked'] = 'answerKey' in json.dumps(payload) or 'correctOptionId' in json.dumps(payload)
    return shape


def flow(base, conn, teacher, run):
    student = {'uid': f'p4-aluno-{run}', 'email': f'p4-aluno-{run}@teste.local'}
    marks = Placeholders({student['uid']: '<student>', student['email']: '<student-email>'})
    steps = []

    def step(label, method, path, body=None, who=student, transform=None):
        status, payload = call(base, method, path, who, body)
        steps.append((label, status, transform(payload) if transform else payload))
        return status, payload

    step('perfil', 'PUT', '/api/me/profile', {'preferredName': 'Aluna P4', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_MEDICA'})
    step('progresso vazio', 'GET', '/api/me/progress')
    step('trilha iniciar', 'POST', '/api/me/trail/initialize', {})
    step('trilha iniciar de novo', 'POST', '/api/me/trail/initialize', {})
    step('introdução', 'POST', '/api/me/trail/introduction/complete', {})
    step('introdução de novo', 'POST', '/api/me/trail/introduction/complete', {})
    step('conteúdo fase inválida', 'POST', '/api/me/trail/content/complete', {'phaseNumber': 7})
    step('conteúdo fase 2 antes da 1', 'POST', '/api/me/trail/content/complete', {'phaseNumber': 2})
    step('conteúdo fase 1', 'POST', '/api/me/trail/content/complete', {'phaseNumber': '1'})

    # Início de sessão pela API (sorteio próprio): estrutura e envio correto
    # lido do gabarito gravado.
    step('iniciar fase inválida', 'POST', '/api/activity/sessions/start', {'phaseNumber': 5})
    for phase in (1, 2, 3, 4):
        body = {'phaseNumber': phase, **({'variantId': 'rafael-vape'} if phase == 2 else {})}
        step(f'iniciar fase {phase}', 'POST', '/api/activity/sessions/start', body, transform=session_shape)
    step('iniciar personagem inexistente', 'POST', '/api/activity/sessions/start', {'phaseNumber': 2, 'variantId': 'ninguem'})

    seeds = {1: 11, 2: 22, 3: 33, 4: 44}
    sessions = {}
    for phase, seed in seeds.items():
        items = bank_items(conn, engine.ACTIVITY_IDS_BY_PHASE[phase])
        prepared = engine.build_static_session(phase, items=items, random=lcg(seed))
        sessions[phase] = (insert_session(conn, student['uid'], phase, prepared), prepared)
        if phase != 3:
            wrong = engine.build_static_session(phase, items=items, random=lcg(seed + 1))
            sessions[f'{phase}-wrong'] = (insert_session(conn, student['uid'], phase, wrong), wrong)

    # Fase 1: errada, depois certa, repetição e erro de respostas.
    wrong_id, wrong = sessions['1-wrong']
    step('fase 1 envio incompleto', 'POST', f'/api/activity/sessions/{wrong_id}/submit',
         {'answers': answers_for(1, wrong['answerKey'], 'wrong')[1:]})
    step('fase 1 envio duplicado', 'POST', f'/api/activity/sessions/{wrong_id}/submit',
         {'answers': answers_for(1, wrong['answerKey'], 'wrong')[:4] + answers_for(1, wrong['answerKey'], 'wrong')[:1]})
    step('fase 1 reprovada', 'POST', f'/api/activity/sessions/{wrong_id}/submit',
         {'answers': answers_for(1, wrong['answerKey'], 'wrong')})
    right_id, right = sessions[1]
    step('fase 1 aprovada', 'POST', f'/api/activity/sessions/{right_id}/submit',
         {'answers': answers_for(1, right['answerKey'], 'correct')})
    step('fase 1 repetição', 'POST', f'/api/activity/sessions/{right_id}/submit',
         {'answers': answers_for(1, right['answerKey'], 'wrong')})
    step('sessão inexistente', 'POST', f'/api/activity/sessions/{uuid.uuid4()}/submit', {'answers': []})
    step('etapa em sessão da fase 1', 'POST', f'/api/activity/sessions/{right_id}/step', {'itemId': 'x'})
    step('conteúdo fase 2', 'POST', '/api/me/trail/content/complete', {'phaseNumber': 2})

    for phase in (2, 4):
        wrong_id, wrong = sessions[f'{phase}-wrong']
        step(f'fase {phase} reprovada', 'POST', f'/api/activity/sessions/{wrong_id}/submit',
             {'answers': answers_for(phase, wrong['answerKey'], 'wrong')})
        right_id, right = sessions[phase]
        step(f'fase {phase} aprovada', 'POST', f'/api/activity/sessions/{right_id}/submit',
             {'answers': answers_for(phase, right['answerKey'], 'correct')})
        if phase == 2:
            step('conteúdo fase 3', 'POST', '/api/me/trail/content/complete', {'phaseNumber': 3})

    # Fase 3: missão etapa por etapa (um caminho por etapa e faixa de crédito).
    mission_id, mission = sessions[3]
    current = mission['publicPayload']['mission']['currentItem']
    step('fase 3 envio antes de terminar', 'POST', f'/api/activity/sessions/{mission_id}/submit', {})
    step('fase 3 etapa errada', 'POST', f'/api/activity/sessions/{mission_id}/step', {'itemId': 'id-999', 'choiceId': 'A'})
    for index in range(6):
        choice = 'DCBADC'[index]
        status, payload = step(f'fase 3 etapa {index + 1}', 'POST', f'/api/activity/sessions/{mission_id}/step',
                               {'itemId': current['itemId'], 'choiceId': choice.lower() if index == 2 else choice})
        current = (payload or {}).get('nextItem') or current
    step('fase 3 etapa depois do fim', 'POST', f'/api/activity/sessions/{mission_id}/step', {'itemId': current['itemId'], 'choiceId': 'A'})
    step('fase 3 envio', 'POST', f'/api/activity/sessions/{mission_id}/submit', {})
    step('conteúdo fase 4', 'POST', '/api/me/trail/content/complete', {'phaseNumber': 4})
    step('progresso final', 'GET', '/api/me/progress')
    step('extrato', 'GET', '/api/me/transactions')
    step('extrato offset', 'GET', '/api/me/transactions?offset=3x')

    # Oficina: equipe criada pela API Node; o aluno entra pela API testada.
    ends = (datetime.now(timezone.utc) + timedelta(hours=2)).isoformat()
    _, created = call(NODE, 'POST', '/api/teacher/workshops/standalone', teacher, {'name': f'Oficina P4 {run}', 'endsAt': ends})
    if not (created or {}).get('workshop'):
        raise SystemExit(f'oficina não criada: {created}')
    workshop = created['workshop']
    _, team = call(NODE, 'POST', f"/api/teacher/workshops/{workshop['id']}/teams", teacher, {'name': 'Equipe P4'})
    outsider = {'uid': f'p4-fora-{run}', 'email': f'p4-fora-{run}@teste.local'}
    step('oficina sem inscrição', 'POST', '/api/workshop/activities/quiz/sessions', {}, who=outsider)
    step('entrar na oficina', 'POST', '/api/workshop/join', {
        'fullName': 'Aluna P4', 'preferredName': 'Aluna P4', 'className': '1A',
        'joinCode': team['team']['joinCode'], 'avatarId': 'CAPI_MEDICA',
    })
    step('oficina atividade inválida', 'POST', '/api/workshop/activities/nada/sessions', {})
    workshop_sessions = {}
    for key in ('verdadeiro-falso', 'ligar-colunas', 'completar-frases', 'quiz'):
        status, payload = step(f'oficina iniciar {key}', 'POST', f'/api/workshop/activities/{key}/sessions', {}, transform=session_shape)
        workshop_sessions[key] = payload.get('sessionId')
    step('oficina sessão inválida', 'POST', '/api/workshop/activities/sessions/abc/submit', {'answers': []})
    step('oficina sessão regular', 'POST', f'/api/workshop/activities/sessions/{sessions[1][0]}/submit', {'answers': []})
    for index, (key, session_id) in enumerate(workshop_sessions.items()):
        answer_key = conn.execute('SELECT answer_key FROM activity_sessions WHERE id = %s', (session_id,)).fetchone()[0]
        answers = [
            {'itemId': item['itemId'], 'answerIndex': item['correctIndex'] if (position + index) % 3 else item['correctIndex'] + 1}
            for position, item in enumerate(answer_key['answers'])
        ]
        # As questões da oficina vêm do sorteio da própria API: compara a
        # correção posição a posição, não o texto das questões.
        step(f'oficina enviar {key}', 'POST', f'/api/workshop/activities/sessions/{session_id}/submit',
             {'answers': answers}, transform=feedback_shape)
        step(f'oficina repetir {key}', 'POST', f'/api/workshop/activities/sessions/{session_id}/submit', {'answers': []})
    step('oficina ranking', 'GET', '/api/workshop/ranking')
    step('extrato com oficina', 'GET', '/api/me/transactions')
    call(NODE, 'POST', '/api/actions/teacher-period-status', teacher, {'periodId': workshop['competitionPeriodId'], 'status': 'CLOSED'})
    step('oficina encerrada', 'POST', '/api/workshop/activities/quiz/sessions', {})
    return [(label, status, marks(payload)) for label, status, payload in steps]


def feedback_shape(payload):
    if not isinstance(payload, dict) or 'feedback' not in payload:
        return payload
    return {
        **payload,
        'feedback': [
            {'correct': item['correct'], 'keys': sorted(item), 'correctIndexIsInt': isinstance(item['correctIndex'], int)}
            for item in payload['feedback']
        ],
    }


def choice_feedback_shape(payload):
    if not isinstance(payload, dict) or 'feedback' not in payload:
        return payload
    return {
        **payload,
        'feedback': [
            {'hit': item.get('selectedOptionId') == item.get('correctOptionId'), 'keys': sorted(item)}
            for item in payload['feedback']
        ],
    }


def test_mode_flow(base, conn, run):
    """Professor em modo de teste (ativado pela API Node, fase 5)."""
    teacher = {'uid': f'p4-prof-{run}', 'email': f'p4-prof-{run}@teste.local'}
    marks = Placeholders({teacher['uid']: '<teacher>', teacher['email']: '<teacher-email>'})
    call(base, 'PUT', '/api/me/profile', teacher, {'preferredName': 'Prof P4', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_PROFESSORA'})
    conn.execute("UPDATE users SET role = 'TEACHER' WHERE firebase_uid = %s", (teacher['uid'],))
    steps = []

    def step(label, method, path, body=None, transform=None, api=base):
        status, payload = call(api, method, path, teacher, body)
        steps.append((label, status, transform(payload) if transform else payload))
        return status, payload

    step('modo de teste: ativar (Node)', 'POST', '/api/teacher/test-mode/start', {'durationMinutes': 30}, api=NODE)
    step('modo de teste: período', 'GET', '/api/period')
    status, started = step('modo de teste: iniciar fase 1', 'POST', '/api/activity/sessions/start', {'phaseNumber': 1}, transform=session_shape)
    session_id = (started or {}).get('sessionId')
    if session_id:
        answer_key = conn.execute('SELECT answer_key FROM activity_sessions WHERE id = %s', (session_id,)).fetchone()[0]
        # Sessão sorteada pela própria API: compara a correção, não o texto.
        step('modo de teste: enviar fase 1', 'POST', f'/api/activity/sessions/{session_id}/submit',
             {'answers': answers_for(1, answer_key, 'correct')}, transform=choice_feedback_shape)
    step('modo de teste: progresso', 'GET', '/api/me/progress')
    step('modo de teste: encerrar (Node)', 'POST', '/api/teacher/test-mode/end', {}, api=NODE)
    return [(label, status, marks(payload)) for label, status, payload in steps]


def main():
    teacher_uid = sys.argv[1]
    teacher = {'uid': teacher_uid, 'email': f'{teacher_uid}@teste.local'}
    ok = True
    # O PGlite do emulador não guarda prepared statements entre conexões.
    with psycopg.connect(DATABASE_URL, autocommit=True, prepare_threshold=None) as conn:
        node_steps = flow(NODE, conn, teacher, 'n' + secrets.token_hex(3))
        django_steps = flow(DJANGO, conn, teacher, 'd' + secrets.token_hex(3))
        node_steps += test_mode_flow(NODE, conn, 'n' + secrets.token_hex(3))
        django_steps += test_mode_flow(DJANGO, conn, 'd' + secrets.token_hex(3))
    for (label, n_status, n_body), (_, d_status, d_body) in zip(node_steps, django_steps):
        n_body, d_body = scrub(n_body), scrub(d_body)
        same = n_status == d_status and n_body == d_body
        if not same and label in KNOWN_DIFFERENCES:
            print(f'DIFF {label} [{n_status}/{d_status}] (esperada: {KNOWN_DIFFERENCES[label]})')
            continue
        ok = ok and same
        print(('OK   ' if same else 'FAIL ') + f'{label} [{n_status}/{d_status}]')
        if not same:
            print('     node   ' + json.dumps(n_body, ensure_ascii=False, sort_keys=True)[:3000])
            print('     django ' + json.dumps(d_body, ensure_ascii=False, sort_keys=True)[:3000])
    print('RESULTADO:', 'equivalentes' if ok else 'diferenças encontradas')
    return 0 if ok else 1


def scrub(value):
    """Nome da oficina leva o identificador da execução."""
    text = json.dumps(value, ensure_ascii=False)
    for prefix in ('Oficina P4 n', 'Oficina P4 d'):
        while prefix in text:
            start = text.index(prefix)
            text = text[:start] + 'Oficina P4 <run>' + text[start + len(prefix) + 6:]
    return json.loads(text)


if __name__ == '__main__':
    sys.exit(main())
