"""Toda rota da API que o frontend chama existe no Django (fase 6).

Lê os textos '/api/...' de frontend/src, troca as partes dinâmicas (${...}) por
um valor de exemplo e resolve cada caminho nas rotas do Django.
"""
import re
from pathlib import Path

from django.test import SimpleTestCase
from django.urls import Resolver404, resolve

FRONTEND_SRC = Path(__file__).resolve().parents[4] / 'frontend' / 'src'
API_PATH = re.compile(r"""[`'"](/api/[^`'"\s]*)""")


def frontend_paths():
    paths = set()
    for file in FRONTEND_SRC.rglob('*'):
        if file.suffix not in {'.js', '.jsx'} or 'dataconnect-sdk' in file.parts:
            continue
        for match in API_PATH.finditer(file.read_text(encoding='utf-8')):
            path = re.sub(r'\$\{[^}]+\}', 'exemplo', match.group(1)).split('?')[0]
            paths.add((path.rstrip('/') or '/', file.relative_to(FRONTEND_SRC).as_posix()))
    return paths


class FrontendRoutesTests(SimpleTestCase):
    def test_every_frontend_api_path_resolves(self):
        if not FRONTEND_SRC.exists():
            self.skipTest('frontend/src não está disponível')
        paths = frontend_paths()
        self.assertGreater(len(paths), 20)
        missing = []
        for path, source in sorted(paths):
            # Prefixos montados em tempo de execução (ex.: '/api/workshop/activities/' + ...).
            candidate = path if not path.endswith(('/activities', '/sessions')) else f'{path}/exemplo/sessions'
            try:
                resolve(candidate)
            except Resolver404:
                missing.append((path, source))
        self.assertEqual(missing, [])
