"""Equivalência do motor de atividades com a versão JS.

fixtures/engine_golden.json é gerado por scripts/generate_engine_golden.mjs
rodando o motor JS (functions/src) com os mesmos sorteios. Aqui o porte
Python repete cada caso e precisa devolver exatamente a mesma saída, ou o
mesmo erro com a mesma mensagem.
"""
import copy
import json
from pathlib import Path

from django.test import SimpleTestCase

from core.engine import activity, workshop
from core.engine.js import EngineError

GOLDEN = json.loads((Path(__file__).parent / 'fixtures' / 'engine_golden.json').read_text(encoding='utf-8'))
BANKS = GOLDEN['banks']
CASES = GOLDEN['cases']


def lcg(seed):
    state = seed & 0xFFFFFFFF

    def random():
        nonlocal state
        state = (1664525 * state + 1013904223) % 4294967296
        return state / 4294967296

    return random


def capture(fn):
    try:
        return {'ok': json.loads(json.dumps(fn()))}
    except EngineError as error:
        return {'error': error.message, 'errorType': 'Error'}
    except (TypeError, AttributeError, KeyError, IndexError) as error:
        return {'error': str(error), 'errorType': 'TypeError'}


def without_items(captured):
    if 'ok' not in captured or not isinstance(captured['ok'].get('answerKey'), dict):
        return captured
    answer_key = {key: value for key, value in captured['ok']['answerKey'].items() if key != 'items'}
    return {'ok': {**captured['ok'], 'answerKey': answer_key}}


class EngineGoldenTests(SimpleTestCase):
    maxDiff = None

    def assert_same(self, expected, actual, label):
        if expected.get('errorType') == 'TypeError':
            # Erros de tipo do JS viram 500 nas duas APIs; a mensagem não importa.
            self.assertEqual(actual.get('errorType'), 'TypeError', label)
        else:
            self.assertEqual(actual, expected, label)

    def test_build_static_session(self):
        for case in CASES['build']:
            args = case['args']
            with self.subTest(**{k: v for k, v in args.items() if k != 'seenItemIds'}, seen=len(args['seenItemIds'])):
                actual = capture(lambda: activity.build_static_session(
                    args['phase'],
                    items=copy.deepcopy(BANKS[str(args['phase'])]),
                    random=lcg(args['seed']),
                    variant_id=args['variantId'],
                    seen_item_ids=args['seenItemIds'],
                ))
                self.assert_same(case['result'], actual, args)

    def test_score_activity_session(self):
        for case in CASES['score']:
            args = case['args']
            ref = args.get('buildRef')
            answer_key = args.get('answerKey') if ref is None else CASES['build'][ref]['result']['ok']['answerKey']
            with self.subTest(phase=args['phase'], seed=args['seed'], label=args['label']):
                actual = capture(lambda: activity.score_activity_session(
                    args['phase'], copy.deepcopy(answer_key), copy.deepcopy(args['answers']),
                ))
                self.assert_same(case['result'], actual, args['label'])

    def test_ilusao_dinheiro_mission(self):
        items = BANKS['3']
        for case in CASES['ilusao']:
            seed = case['seed']
            with self.subTest(seed=seed):
                random = lcg(seed)
                built = capture(lambda: activity.build_static_session(
                    3, items=copy.deepcopy(items), random=random, seen_item_ids=case['seenItemIds'],
                ))
                expected_build = case['build']
                self.assert_same(expected_build, built if seed == 1 else without_items(built), 'build')
                key = built['ok']['answerKey']
                for index, step in enumerate(case['steps']):
                    output = capture(lambda: activity.advance_ilusao_dinheiro_session(
                        copy.deepcopy(key), copy.deepcopy(step['input']), random,
                    ))
                    self.assert_same(step['output'], without_items(output), f'etapa {index}')
                    if 'ok' in output:
                        key = output['ok']['answerKey']
                first_key = built['ok']['answerKey']
                first_item = built['ok']['publicPayload']['mission']['currentItem']['itemId']
                stage_two = next(item['itemId'] for item in items if item['stage'] == 2)
                self.assert_same(case['extra']['wrongStage'], without_items(capture(
                    lambda: activity.advance_ilusao_dinheiro_session(
                        copy.deepcopy(first_key), {'itemId': stage_two, 'choiceId': 'A'}, lcg(seed)),
                )), 'wrongStage')
                self.assert_same(case['extra']['invalidChoice'], without_items(capture(
                    lambda: activity.advance_ilusao_dinheiro_session(
                        copy.deepcopy(first_key), {'itemId': first_item, 'choiceId': 'Z'}, lcg(seed)),
                )), 'invalidChoice')
                answers = key.get('progress', {}).get('answers', [])
                self.assert_same(case['score'], capture(
                    lambda: activity.score_activity_session(3, copy.deepcopy(key), copy.deepcopy(answers))), 'score')
                self.assert_same(case['scoreShort'], capture(
                    lambda: activity.score_activity_session(3, copy.deepcopy(key), copy.deepcopy(answers[1:]))), 'short')
                off_path_id = next(
                    item['itemId'] for item in items
                    if item['stage'] == 4 and not any(a['decisionId'] == item['itemId'] for a in answers)
                )
                off_path = [
                    {**answer, 'decisionId': off_path_id} if index == 3 else answer
                    for index, answer in enumerate(answers)
                ]
                self.assert_same(case['scoreOffPath'], capture(
                    lambda: activity.score_activity_session(3, copy.deepcopy(key), off_path)), 'offPath')

    def test_workshop_build(self):
        for case in CASES['workshopBuild']:
            args = case['args']
            with self.subTest(key=args['activityKey'], seed=args['seed'], seen=len(args['seenItemIds'])):
                actual = capture(lambda: workshop.build_workshop_activity_session(
                    args['activityKey'], random=lcg(args['seed']), seen_item_ids=args['seenItemIds'],
                ))
                self.assert_same(case['result'], actual, args)

    def test_workshop_score(self):
        for case in CASES['workshopScore']:
            args = case['args']
            ref = args.get('buildRef')
            answer_key = args.get('answerKey') if ref is None else CASES['workshopBuild'][ref]['result']['ok']['answerKey']
            with self.subTest(key=args['activityKey'], seed=args['seed'], label=args['label']):
                actual = capture(lambda: workshop.score_workshop_activity_session(
                    copy.deepcopy(answer_key), copy.deepcopy(args['answers']),
                ))
                self.assert_same(case['result'], actual, args['label'])
