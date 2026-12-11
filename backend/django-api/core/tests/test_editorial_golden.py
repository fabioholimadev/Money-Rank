"""Equivalência da validação editorial (core/engine/editorial.py) com a versão JS.

fixtures/editorial_golden.json é gerado por scripts/generate_editorial_golden.mjs.
As mutações são reaplicadas aqui; conteúdos aprovados são comparados pelo
hash do JSON com chaves ordenadas (o que inclui as URLs normalizadas).
"""
import copy
import hashlib
import json
import re
from pathlib import Path

from django.test import SimpleTestCase

from core.engine import editorial
from core.engine.js import EngineError

GOLDEN = json.loads((Path(__file__).parent / 'fixtures' / 'editorial_golden.json').read_text(encoding='utf-8'))
LONG = 'x' * 2500


def digest(value):
    text = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':'))
    return hashlib.sha256(text.encode('utf-8')).hexdigest()


def capture(fn):
    try:
        return {'ok': digest(fn())}
    except EngineError as error:
        return {'error': error.message, 'errorType': 'Error'}
    except (TypeError, AttributeError, KeyError) as error:
        return {'error': str(error), 'errorType': 'TypeError'}


def _upper_host(text):
    return re.sub(r'^https://([^/]+)', lambda m: f'HTTPS://{m.group(1).upper()}:443', text, flags=re.IGNORECASE)


MUTATIONS = {
    'null': lambda value: None,
    'empty': lambda value: '',
    'number': lambda value: 7,
    'long': lambda value: LONG,
    'spaced': lambda value: f"  {value.replace(' ', ' \t ')} " if isinstance(value, str) else '  x  ',
    'object': lambda value: {},
    'list': lambda value: [],
    'http': lambda value: re.sub(r'^https:', 'http:', value, flags=re.IGNORECASE) if isinstance(value, str) else value,
    'upperHost': lambda value: _upper_host(value) if isinstance(value, str) else value,
    'dotted': lambda value: f'{value}/./a/../b c' if isinstance(value, str) else value,
    'upperId': lambda value: value.upper() if isinstance(value, str) else value,
    'stringNumber': lambda value: f' {value} ' if isinstance(value, (int, float)) and not isinstance(value, bool) else value,
}


def mutate(payload, path, name):
    payload = copy.deepcopy(payload)
    parent = payload
    for key in path[:-1]:
        parent = parent[key]
    key = path[-1]
    if name == 'remove':
        if isinstance(parent, list):
            parent.pop(key)
        else:
            parent.pop(key, None)
    else:
        parent[key] = MUTATIONS[name](parent[key])
    return payload


class EditorialGoldenTests(SimpleTestCase):
    maxDiff = None

    def seed_payload(self, entity_type, key):
        seed = GOLDEN['seed']
        if entity_type == 'LEARNING_MODULE':
            return next(item['payload'] for item in seed['learningModules'] if item['moduleKey'] == key)
        return next(item['payload'] for item in seed['activityDefinitions'] if item['activityKey'] == key)

    def test_validate_payloads(self):
        failures = []
        for case in GOLDEN['cases']:
            base_key = re.sub(r'-x$', '', case['key'])
            payload = self.seed_payload(case['type'], base_key)
            if case['path'] is not None:
                payload = mutate(payload, case['path'], case['mutation'])
            actual = capture(lambda: editorial.validate_editorial_payload(
                case['type'], copy.deepcopy(payload), case['key'], case['phase'],
            ))
            expected = case['result']
            same = actual.get('errorType') == 'TypeError' if expected.get('errorType') == 'TypeError' else actual == expected
            if not same:
                failures.append((case['key'], case['path'], case['mutation'], expected, actual))
        self.assertEqual(failures[:10], [], f"{len(failures)} de {len(GOLDEN['cases'])} validações diferentes")

    def test_pedagogical_approval(self):
        failures = []
        for case in GOLDEN['approvals']:
            actual = capture(lambda: editorial.validate_pedagogical_approval(
                copy.deepcopy(case['payload']),
                entity_type=case['type'], key=case['key'], approved_research_reviews=copy.deepcopy(case['research']),
            ))
            if actual != case['result']:
                failures.append((case['key'], case['label'], case['type'], case['result'], actual))
        self.assertEqual(failures, [])

    def test_normalize_text(self):
        for case in GOLDEN['texts']:
            with self.subTest(value=case['value']):
                try:
                    actual = {'ok': editorial.normalize_editorial_text(case['value'], 'Campo', case['min'], case['max'])}
                except EngineError as error:
                    actual = {'error': error.message}
                self.assertEqual(actual, case['result'])
