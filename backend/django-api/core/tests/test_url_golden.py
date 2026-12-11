"""Equivalência do parser WHATWG (core/engine/whatwg_url.py) com o new URL() do Node.

fixtures/url_golden.json é gerado por scripts/generate_url_golden.mjs.
"""
import json
from pathlib import Path

from django.test import SimpleTestCase

from core.engine import editorial, whatwg_url
from core.engine.js import EngineError

CASES = json.loads((Path(__file__).parent / 'fixtures' / 'url_golden.json').read_text(encoding='utf-8'))


def capture(fn):
    try:
        return {'ok': fn()}
    except EngineError as error:
        return {'error': error.message}


def parsed(text):
    try:
        url = whatwg_url.parse(text)
    except whatwg_url.URLError:
        return None
    return {
        'href': url.href(),
        'protocol': url.protocol,
        'hostname': url.hostname,
        'pathname': url.pathname,
        'v': url.search_param('v'),
        'start': url.search_param('start'),
    }


class UrlGoldenTests(SimpleTestCase):
    maxDiff = None

    def test_new_url(self):
        failures = [
            (case['input'], case['url'], parsed(case['input']))
            for case in CASES if parsed(case['input']) != case['url']
        ]
        self.assertEqual(failures, [], f'{len(failures)} de {len(CASES)} URLs diferentes')

    def test_require_https_url(self):
        failures = [
            (case['input'], case['https'], capture(lambda: editorial.require_https_url(case['input'], 'URL')))
            for case in CASES
            if capture(lambda: editorial.require_https_url(case['input'], 'URL')) != case['https']
        ]
        self.assertEqual(failures, [])

    def test_normalize_video_embed_url(self):
        failures = [
            (case['input'], case['video'], capture(lambda: editorial.normalize_video_embed_url(case['input'])))
            for case in CASES
            if capture(lambda: editorial.normalize_video_embed_url(case['input'])) != case['video']
        ]
        self.assertEqual(failures, [])
