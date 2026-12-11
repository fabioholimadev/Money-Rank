"""Teste de carga da API Django: uma turma inteira usando o sistema ao mesmo tempo.

Simula N alunos que, todos juntos, entram no sistema, completam o perfil,
abrem o painel, fazem a trilha inicial e respondem a atividade da fase 1.
Mede o tempo de cada rota (mediana, p95 e máximo) e conta os erros.

Só funciona com a API no ambiente de teste (`MONEYRANK_ENV=test`), porque usa
os cabeçalhos `x-test-*` no lugar do login do Google. Use um banco local ou de
demonstração: o script cria alunos de verdade no banco (com e-mail
`carga-...@teste.local`). Nunca rode contra produção.

    # terminal 1: a API (banco com `migrate` e `seed_initial_data`)
    MONEYRANK_ENV=test DATABASE_URL=postgresql://... gunicorn moneyrank.wsgi --workers 1
    # terminal 2: 40 alunos ao mesmo tempo
    python scripts/load_test.py --base-url http://127.0.0.1:8000 --students 40

Só usa a biblioteca padrão do Python.
"""
import argparse
import json
import statistics
import sys
import threading
import time
import urllib.error
import urllib.request
import uuid
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor


class Client:
    def __init__(self, base_url, uid, email, timings, errors):
        self.base_url = base_url.rstrip('/')
        self.uid = uid
        self.email = email
        self.timings = timings
        self.errors = errors

    def call(self, method, path, body=None, label=None):
        label = label or f'{method} {path}'
        data = None if body is None else json.dumps(body).encode()
        request = urllib.request.Request(self.base_url + path, data=data, method=method, headers={
            'content-type': 'application/json',
            'x-test-uid': self.uid,
            'x-test-email': self.email,
            'x-test-app-check': 'valid',
        })
        started = time.perf_counter()
        status, payload = 0, None
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                status = response.status
                payload = json.loads(response.read() or b'null')
        except urllib.error.HTTPError as error:
            status = error.code
            try:
                payload = json.loads(error.read() or b'null')
            except ValueError:
                payload = None
        except Exception as error:  # noqa: BLE001 - conexão recusada, tempo esgotado etc.
            payload = {'error': type(error).__name__, 'message': str(error)}
        elapsed = (time.perf_counter() - started) * 1000
        self.timings[label].append(elapsed)
        if not 200 <= status < 300:
            code = (payload or {}).get('error') if isinstance(payload, dict) else None
            self.errors[(label, status, code)] += 1
        return status, payload


def student_journey(base_url, run_id, index, timings, errors, start_barrier):
    uid = f'carga-{run_id}-{index:03d}'
    client = Client(base_url, uid, f'{uid}@teste.local', timings, errors)
    start_barrier.wait()
    client.call('PUT', '/api/me/profile', {
        'preferredName': f'Aluno {index:03d}', 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_CIENTISTA',
    })
    client.call('GET', '/api/me/profile')
    client.call('GET', '/api/period')
    client.call('GET', '/api/ranking')
    client.call('POST', '/api/me/trail/initialize', {})
    client.call('POST', '/api/me/trail/introduction/complete', {})
    client.call('POST', '/api/me/trail/content/complete', {'phaseNumber': 1})
    status, session = client.call('POST', '/api/activity/sessions/start', {'phaseNumber': 1})
    if status == 201 and isinstance(session, dict):
        # Metade da turma acerta tudo que puder (primeira opção), a outra erra de propósito.
        answers = []
        for question in session.get('questions', []):
            options = question.get('options') or [{}]
            option = options[0] if index % 2 == 0 else options[-1]
            answers.append({'questionId': question.get('id') or question.get('itemId'),
                            'optionId': option.get('id') or option.get('optionId')})
        client.call('POST', f"/api/activity/sessions/{session['sessionId']}/submit", {'answers': answers},
                    label='POST /api/activity/sessions/:id/submit')
    client.call('GET', '/api/me/progress')
    client.call('GET', '/api/me/transactions')
    client.call('GET', '/api/ranking')


def percentile(values, fraction):
    ordered = sorted(values)
    position = max(0, min(len(ordered) - 1, round(fraction * (len(ordered) - 1))))
    return ordered[position]


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--base-url', default='http://127.0.0.1:8000')
    parser.add_argument('--students', type=int, default=40)
    args = parser.parse_args()

    if not any(host in args.base_url for host in ('127.0.0.1', 'localhost')):
        print('Aviso: o endereço não é local. Confirme que a API é de teste ou demonstração.', file=sys.stderr)

    timings = defaultdict(list)
    errors = defaultdict(int)
    run_id = uuid.uuid4().hex[:6]
    barrier = threading.Barrier(args.students)
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.students) as pool:
        futures = [pool.submit(student_journey, args.base_url, run_id, index, timings, errors, barrier)
                   for index in range(args.students)]
        for future in futures:
            future.result()
    total = time.perf_counter() - started

    requests = sum(len(values) for values in timings.values())
    print(f'{args.students} alunos ao mesmo tempo, {requests} requisições em {total:.1f} s '
          f'({requests / total:.1f} req/s)\n')
    print(f'{"rota":48} {"n":>4} {"mediana":>9} {"p95":>9} {"máx":>9}')
    for label, values in timings.items():
        print(f'{label:48} {len(values):4d} {statistics.median(values):7.0f}ms '
              f'{percentile(values, 0.95):7.0f}ms {max(values):7.0f}ms')
    if errors:
        print('\nrespostas fora de 2xx:')
        for (label, status, code), count in sorted(errors.items()):
            print(f'  {count:4d} x {status} {code or ""} em {label}')
    else:
        print('\nnenhum erro')
    return 1 if any(status == 0 or status >= 500 for (_, status, _) in errors) else 0


if __name__ == '__main__':
    sys.exit(main())
