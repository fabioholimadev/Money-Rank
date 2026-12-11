"""Compara o Estúdio editorial (fase 5, parte 2) entre a API Node e a API Django.

As duas APIs precisam estar em modo de teste no mesmo banco do emulador (veja
compare_phase2.py). Uso:

    python scripts/compare_phase5_studio.py

O conteúdo editorial é compartilhado e a publicação arquiva a versão anterior.
Por isso o script fotografa as tabelas editoriais, roda o roteiro na API Node,
restaura a foto, roda o mesmo roteiro na API Django e restaura de novo. Em
pontos do roteiro, as duas APIs leem o Estúdio ao mesmo tempo (leitura
cruzada) e as respostas precisam ser idênticas.

Envio de arquivo: só casos recusados antes do envio (a configuração local
aponta para o bucket real do Storage).
"""
import copy
import json
import os
import re
import secrets
import sys
from pathlib import Path

import psycopg
from psycopg.types.json import Jsonb

sys.path.insert(0, str(Path(__file__).resolve().parent))

from compare_phase3 import Placeholders, call  # noqa: E402

NODE = os.environ.get('NODE_API', 'http://127.0.0.1:8081')
DJANGO = os.environ.get('DJANGO_API', 'http://127.0.0.1:8001')
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')
SEED = json.loads((Path(__file__).resolve().parent.parent / 'core' / 'engine' / 'data' / 'editorial_seed.json').read_text(encoding='utf-8'))
TABLES = ['learning_module_versions', 'activity_definition_versions', 'research_reviews', 'content_assets', 'editorial_audit_log']
VOLATILE = {'requestId', 'diagnosticCode'}


def snapshot(conn):
    data = {}
    for table in TABLES:
        cursor = conn.execute(f'SELECT * FROM {table}')
        columns = [column.name for column in cursor.description]
        data[table] = (columns, [dict(zip(columns, row)) for row in cursor.fetchall()])
    return data


def restore(conn, data):
    with conn.transaction():
        for table in TABLES:
            columns, rows = data[table]
            ids = [row['id'] for row in rows]
            conn.execute(f'DELETE FROM {table} WHERE NOT (id = ANY(%s))', (ids,))
            for row in rows:
                values = [Jsonb(value) if isinstance(value, (dict, list)) else value for value in row.values()]
                sets = ', '.join(f'{column} = %s' for column in columns if column != 'id')
                conn.execute(
                    f'UPDATE {table} SET {sets} WHERE id = %s',
                    [value for column, value in zip(columns, values) if column != 'id'] + [row['id']],
                )


COMPACT_UUID = re.compile(r'^[0-9a-f]{32}$')


def strip(value):
    """Tira campos voláteis e põe UUIDs no formato canônico: a API Node devolve
    os das consultas tipadas sem hífens; o Django, sempre com hífens."""
    if isinstance(value, dict):
        return {key: strip(item) for key, item in value.items() if key not in VOLATILE}
    if isinstance(value, list):
        return [strip(item) for item in value]
    if isinstance(value, str) and COMPACT_UUID.match(value):
        return f'{value[:8]}-{value[8:12]}-{value[12:16]}-{value[16:20]}-{value[20:]}'
    return value


def seed_payload(kind, key):
    if kind == 'LEARNING_MODULE':
        return copy.deepcopy(next(item['payload'] for item in SEED['learningModules'] if item['moduleKey'] == key))
    return copy.deepcopy(next(item['payload'] for item in SEED['activityDefinitions'] if item['activityKey'] == key))


def flow(base, conn, run, cross):
    teacher = {'uid': f'p5s-prof-{run}', 'email': f'p5s-prof-{run}@teste.local'}
    student = {'uid': f'p5s-aluno-{run}', 'email': f'p5s-aluno-{run}@teste.local'}
    marks = Placeholders({teacher['uid']: '<teacher>', student['uid']: '<student>'})
    call(base, 'PUT', '/api/me/profile', teacher, {'preferredName': 'Prof Estúdio', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_PROFESSORA'})
    call(base, 'PUT', '/api/me/profile', student, {'preferredName': 'Aluna Estúdio', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_MEDICA'})
    conn.execute("UPDATE users SET role = 'TEACHER' WHERE firebase_uid = %s", (teacher['uid'],))
    steps = []

    def action(label, name, body, who=teacher):
        status, payload = call(base, 'POST', f'/api/actions/{name}', who, body)
        steps.append((label, status, payload))
        return payload or {}

    for key in ('introducao', 'perigo-doce', 'nada', 'A B'):
        action(f'conteúdo publicado {key}', 'published-learning-content', {'moduleKey': key}, who=student)
    for key in ('perigo-doce-quiz', 'custo-vicio', 'ilusao-dinheiro-caminhos-v1', 'engenharia-desejo-fato-fake-v1', 'nada'):
        action(f'catálogo publicado {key}', 'published-activity-catalog', {'activityKey': key}, who=student)
    action('estúdio aluno', 'teacher-studio-load', {}, who=student)
    cross('estúdio inicial', teacher)
    action('rascunho tipo inválido', 'teacher-studio-create-draft', {'type': 'livro', 'key': 'perigo-doce'})
    action('rascunho chave inválida', 'teacher-studio-create-draft', {'type': 'LEARNING_MODULE', 'key': 'Perigo Doce'})
    action('rascunho inexistente', 'teacher-studio-create-draft', {'type': 'learning_module', 'key': 'nao-existe'})
    draft = action('rascunho módulo', 'teacher-studio-create-draft', {'type': 'LEARNING_MODULE', 'key': 'perigo-doce'})
    action('rascunho módulo de novo', 'teacher-studio-create-draft', {'type': 'LEARNING_MODULE', 'key': 'perigo-doce'})
    version_id = draft.get('versionId', '')
    payload = seed_payload('LEARNING_MODULE', 'perigo-doce')
    payload['title'] = '  Perigo   do Doce — edição  '
    payload['materialSlots']['video']['embedUrl'] = ' https://YOUTU.BE/LKXPRhJjOpQ?start=0012&x=1 '
    if payload['materialSlots'].get('slides', {}).get('status') == 'available':
        payload['materialSlots']['slides']['embedUrl'] = 'https://Docs.Google.com:443/presentation/./d/../d/abc ç/pub?a=1 2'
    action('salvar versão inválida', 'teacher-studio-save-draft', {'type': 'LEARNING_MODULE', 'versionId': 'x', 'title': 'Título', 'changeSummary': 'Resumo', 'payload': payload})
    action('salvar título curto', 'teacher-studio-save-draft', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'title': 'T', 'changeSummary': 'Resumo da mudança', 'payload': payload})
    broken = copy.deepcopy(payload)
    broken['materialSlots']['video']['embedUrl'] = 'https://www.youtube.com/playlist?list=PL1'
    action('salvar vídeo de playlist', 'teacher-studio-save-draft', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'title': 'Título novo', 'changeSummary': 'Resumo da mudança', 'payload': broken})
    action('salvar rascunho', 'teacher-studio-save-draft', {'type': 'LEARNING_MODULE', 'versionId': version_id.replace('-', '').upper(), 'title': ' Título   novo ', 'changeSummary': 'Resumo da mudança', 'payload': payload})
    cross('estúdio com rascunho', teacher)
    action('publicar rascunho', 'teacher-studio-publish', {'type': 'LEARNING_MODULE', 'versionId': version_id})
    action('enviar para revisão', 'teacher-studio-submit-review', {'type': 'LEARNING_MODULE', 'versionId': version_id})
    action('enviar de novo', 'teacher-studio-submit-review', {'type': 'LEARNING_MODULE', 'versionId': version_id})
    action('salvar em revisão', 'teacher-studio-save-draft', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'title': 'Título novo', 'changeSummary': 'Resumo da mudança', 'payload': payload})
    action('publicar módulo', 'teacher-studio-publish', {'type': 'LEARNING_MODULE', 'versionId': version_id})
    action('conteúdo publicado depois', 'published-learning-content', {'moduleKey': 'perigo-doce'}, who=student)
    cross('estúdio publicado', teacher)

    activity = action('rascunho atividade', 'teacher-studio-create-draft', {'type': 'ACTIVITY_DEFINITION', 'key': 'perigo-doce-quiz'})
    activity_id = activity.get('versionId', '')
    action('salvar atividade', 'teacher-studio-save-draft', {'type': 'ACTIVITY_DEFINITION', 'versionId': activity_id, 'title': 'Quiz revisado', 'changeSummary': 'Ajuste de fontes', 'payload': seed_payload('ACTIVITY_DEFINITION', 'perigo-doce-quiz')})
    action('revisão atividade', 'teacher-studio-submit-review', {'type': 'ACTIVITY_DEFINITION', 'versionId': activity_id})
    action('publicar sem aprovação', 'teacher-studio-publish', {'type': 'ACTIVITY_DEFINITION', 'versionId': activity_id})
    action('pesquisa URL http', 'teacher-studio-create-research', {'activityKey': 'perigo-doce-quiz', 'factKey': 'who-free-sugars-limit', 'title': 'OMS', 'claim': 'Afirmação longa o bastante para passar.', 'sourceUrl': 'http://who.int/x'})
    action('pesquisa origem inválida', 'teacher-studio-create-research', {'proposedBy': 'aluno'})
    research = action('pesquisa', 'teacher-studio-create-research', {'activityKey': 'perigo-doce-quiz', 'factKey': 'who-free-sugars-limit', 'title': ' OMS  açúcares ', 'claim': 'Afirmação longa o bastante para passar.', 'sourceUrl': 'https://WWW.WHO.INT/publications/./i/item/9789241549028'})
    review_id = research.get('reviewId', '')
    action('revisar decisão inválida', 'teacher-studio-review-research', {'reviewId': review_id, 'status': 'ok'})
    action('revisar pesquisa', 'teacher-studio-review-research', {'reviewId': review_id, 'status': 'teacher_approved', 'reviewNotes': '  Conferida  '})
    action('revisar de novo', 'teacher-studio-review-research', {'reviewId': review_id, 'status': 'REJECTED'})
    action('arquivo tipo inválido', 'teacher-studio-upload-asset', {'type': 'X', 'versionId': version_id, 'fileName': 'a.pdf', 'mimeType': 'application/pdf', 'base64': 'JVBERi0='})
    action('arquivo extensão', 'teacher-studio-upload-asset', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'fileName': 'a.exe', 'mimeType': 'application/pdf', 'base64': 'JVBERi0='})
    action('arquivo base64', 'teacher-studio-upload-asset', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'fileName': 'a.pdf', 'mimeType': 'application/pdf', 'base64': '%%%'})
    action('arquivo assinatura', 'teacher-studio-upload-asset', {'type': 'LEARNING_MODULE', 'versionId': version_id, 'fileName': 'a.pdf', 'mimeType': 'application/pdf', 'base64': 'QUJDREVGRw=='})
    cross('estúdio final', teacher)
    return [(label, status, marks(strip(payload))) for label, status, payload in steps]


def main():
    ok = True
    cross_results = []

    with psycopg.connect(DATABASE_URL, autocommit=True, prepare_threshold=None) as conn:
        def cross(label, who):
            node = call(NODE, 'POST', '/api/actions/teacher-studio-load', who, {})
            django = call(DJANGO, 'POST', '/api/actions/teacher-studio-load', who, {})
            cross_results.append((label, node[0], django[0], strip(node[1]) == strip(django[1]), node, django))

        # Garante o seed editorial antes da foto, para nenhuma API criá-lo no roteiro.
        call(NODE, 'POST', '/api/actions/published-learning-content', {'uid': 'p5s-seed', 'email': 'p5s-seed@teste.local'}, {'moduleKey': 'introducao'})
        photo = snapshot(conn)
        try:
            node_steps = flow(NODE, conn, 'n' + secrets.token_hex(3), cross)
            restore(conn, photo)
            django_steps = flow(DJANGO, conn, 'd' + secrets.token_hex(3), cross)
        finally:
            restore(conn, photo)

    for (label, n_status, n_body), (_, d_status, d_body) in zip(node_steps, django_steps):
        same = n_status == d_status and n_body == d_body
        ok = ok and same
        print(('OK   ' if same else 'FAIL ') + f'{label} [{n_status}/{d_status}]')
        if not same:
            print('     node   ' + json.dumps(n_body, ensure_ascii=False, sort_keys=True)[:2500])
            print('     django ' + json.dumps(d_body, ensure_ascii=False, sort_keys=True)[:2500])
    for label, n_status, d_status, same, node, django in cross_results:
        ok = ok and same and n_status == d_status
        print(('OK   ' if same and n_status == d_status else 'FAIL ') + f'leitura cruzada: {label} [{n_status}/{d_status}]')
        if not same:
            print('     node   ' + json.dumps(strip(node[1]), ensure_ascii=False, sort_keys=True)[:2500])
            print('     django ' + json.dumps(strip(django[1]), ensure_ascii=False, sort_keys=True)[:2500])
    print('RESULTADO:', 'equivalentes' if ok else 'diferenças encontradas')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
