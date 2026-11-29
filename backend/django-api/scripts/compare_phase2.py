"""Compara as rotas da fase 2 entre a API Node e a API Django no mesmo banco.

As duas APIs precisam estar em modo de teste (aceitam x-test-uid):

    API Node   NODE_ENV=test, porta 8081
    API Django MONEYRANK_ENV=test, DATABASE_URL do emulador, porta 8001

Uso:
    python scripts/compare_phase2.py <uid-professor> <uid-aluno> <period-id>

Com --open-window, um período regular DRAFT é aberto por alguns segundos
(janela atual e status SCHEDULED) para comparar também o caminho com período
em vigor; os valores originais são restaurados no fim.
"""
import io
import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone

NODE = os.environ.get('NODE_API', 'http://127.0.0.1:8081')
DJANGO = os.environ.get('DJANGO_API', 'http://127.0.0.1:8001')
VOLATILE = {'requestId', 'diagnosticCode', 'serverTime', 'hm'}
COMPACT_UUID = re.compile(r'^[0-9a-f]{32}$')


def canonical(value):
    if isinstance(value, dict):
        return {key: canonical(item) for key, item in value.items() if key not in VOLATILE}
    if isinstance(value, list):
        return [canonical(item) for item in value]
    if isinstance(value, str) and COMPACT_UUID.match(value):
        return f'{value[:8]}-{value[8:12]}-{value[12:16]}-{value[16:20]}-{value[20:]}'
    return value


def call(base, path, uid):
    request = urllib.request.Request(
        base + path,
        headers={'x-test-uid': uid, 'x-test-email': f'{uid}@teste.local', 'x-test-app-check': 'valid'},
    )
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            return response.status, response.headers.get('Content-Type', ''), response.read(), response.headers
    except urllib.error.HTTPError as error:
        return error.code, error.headers.get('Content-Type', ''), error.read(), error.headers


def workbook_cells(content):
    from openpyxl import load_workbook

    workbook = load_workbook(io.BytesIO(content))
    sheets = {}
    for sheet in workbook.worksheets:
        # A API Node grava o UUID sem hífens quando o período vem da consulta
        # tipada; o Django usa sempre o formato canônico.
        rows = [canonical(list(row)) for row in sheet.iter_rows(values_only=True)]
        sheets[sheet.title] = {
            'rows': rows,
            'freeze': sheet.freeze_panes,
            'filter': sheet.auto_filter.ref,
            'headerBold': all(cell.font.bold for cell in sheet[1]),
        }
    return list(workbook.sheetnames), sheets


def compare(label, path, uid):
    node = call(NODE, path, uid)
    django = call(DJANGO, path, uid)
    problems = []
    if node[0] != django[0]:
        problems.append(f'status {node[0]} != {django[0]}')
    if 'spreadsheetml' in node[1] or 'spreadsheetml' in django[1]:
        if node[3].get('Content-Disposition') != django[3].get('Content-Disposition'):
            problems.append(f"disposition {node[3].get('Content-Disposition')} != {django[3].get('Content-Disposition')}")
        left, right = workbook_cells(node[2]), workbook_cells(django[2])
        if left[0] != right[0]:
            problems.append(f'sheets {left[0]} != {right[0]}')
        for name in left[0]:
            if left[1].get(name) != right[1].get(name):
                problems.append(f'sheet {name} differs:\n  node   {left[1].get(name)}\n  django {right[1].get(name)}')
    else:
        left, right = canonical(json.loads(node[2] or b'null')), canonical(json.loads(django[2] or b'null'))
        if left != right:
            problems.append(
                'body differs:\n  node   ' + json.dumps(left, ensure_ascii=False, sort_keys=True)[:3000]
                + '\n  django ' + json.dumps(right, ensure_ascii=False, sort_keys=True)[:3000]
            )
    print(('OK   ' if not problems else 'FAIL ') + f'{label} [{node[0]}] {path}')
    for problem in problems:
        print('     ' + problem)
    return not problems


def run_suite(teacher, student, period_id):
    cases = [
        ('aluno período', '/api/period', student),
        ('professor período', '/api/period', teacher),
        ('ranking', '/api/ranking', student),
        ('ranking 3DSA', '/api/ranking?classId=3dsa', student),
        ('ranking 3DSB', '/api/ranking?classId=3DSB', student),
        ('períodos professor', '/api/teacher/periods', teacher),
        ('períodos limit=2', '/api/teacher/periods?limit=2', teacher),
        ('períodos limit=0', '/api/teacher/periods?limit=0', teacher),
        ('períodos limit=-3x', '/api/teacher/periods?limit=-3x', teacher),
        ('períodos como aluno', '/api/teacher/periods', student),
        ('painel', f'/api/teacher/dashboard?periodId={period_id}', teacher),
        ('painel período inexistente', '/api/teacher/dashboard?periodId=00000000-0000-4000-8000-000000000000', teacher),
        ('painel id inválido', '/api/teacher/dashboard?periodId=abc', teacher),
        ('painel como aluno', f'/api/teacher/dashboard?periodId={period_id}', student),
        ('export TODAS', f'/api/export.xlsx?periodId={period_id}', teacher),
        ('export 3DSA', f'/api/export.xlsx?periodId={period_id}&classId=3dsa', teacher),
        ('export 3DSB', f'/api/export.xlsx?periodId={period_id}&classId=3DSB', teacher),
        ('export turma inválida', f'/api/export.xlsx?periodId={period_id}&classId=X', teacher),
        ('export id inválido', '/api/export.xlsx?periodId=abc', teacher),
        ('export sem período', '/api/export.xlsx', teacher),
    ]
    return all([compare(*case) for case in cases])


def main():
    args = [arg for arg in sys.argv[1:] if not arg.startswith('--')]
    teacher, student, period_id = args
    ok = run_suite(teacher, student, period_id)
    if '--open-window' in sys.argv:
        import psycopg

        url = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')
        with psycopg.connect(url, autocommit=True) as conn:
            row = conn.execute(
                "SELECT id, status, starts_at, ends_at FROM competition_periods "
                "WHERE scope = 'REGULAR' AND status = 'DRAFT' ORDER BY starts_at LIMIT 1"
            ).fetchone()
            if row is None:
                print('sem período DRAFT para abrir')
                return 1
            now = datetime.now(timezone.utc)
            conn.execute(
                "UPDATE competition_periods SET status = 'SCHEDULED', starts_at = %s, ends_at = %s WHERE id = %s",
                (now - timedelta(hours=1), now + timedelta(hours=1), row[0]),
            )
            try:
                print(f'--- período {row[0]} aberto temporariamente ---')
                ok = run_suite(teacher, student, str(row[0])) and ok
            finally:
                conn.execute(
                    'UPDATE competition_periods SET status = %s, starts_at = %s, ends_at = %s WHERE id = %s',
                    (row[1], row[2], row[3], row[0]),
                )
                print('--- período restaurado ---')
    print('RESULTADO:', 'equivalentes' if ok else 'diferenças encontradas')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
