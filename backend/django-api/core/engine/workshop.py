"""Porte de functions/src/workshopActivityEngine.js (atividades da oficina).

O banco de questões vem de data/workshop_bank.json, gerado a partir de
functions/src/workshopQuestionBank.js por scripts/export_engine_data.mjs.
"""
import json
import math
from pathlib import Path

from .js import EngineError, as_int, js_is_integer, js_number, js_round, js_string, prop, shuffle, truthy

_DATA = json.loads((Path(__file__).parent / 'data' / 'workshop_bank.json').read_text(encoding='utf-8'))
WORKSHOP_ACTIVITY_KEYS = _DATA['activityKeys']
WORKSHOP_QUESTION_BANK = _DATA['questionBank']
CONTENT_VERSION = 'workshop-ciencia-delas-v1'
DEFAULT_ROUND_SIZE = 6
MATCHING_ROUND_SIZE = 4


def activity_definition(activity_key):
    definition = WORKSHOP_ACTIVITY_KEYS.get(activity_key)
    if not definition or not WORKSHOP_QUESTION_BANK.get(activity_key):
        raise EngineError('Atividade da oficina inválida.')
    return definition


def _rotate_options(item, random):
    correct = item['options'][item['correctIndex']]
    options = shuffle(item['options'], random)
    return options, options.index(correct)


def build_workshop_activity_session(activity_key, *, random, seen_item_ids=()):
    definition = activity_definition(activity_key)
    bank = WORKSHOP_QUESTION_BANK[activity_key]
    round_size = MATCHING_ROUND_SIZE if activity_key == 'ligar-colunas' else DEFAULT_ROUND_SIZE
    seen = set(seen_item_ids or [])
    unseen = [item for item in bank if item['itemId'] not in seen]
    pool = unseen if len(unseen) >= round_size else bank
    selected = shuffle(pool, random)[:round_size]
    if activity_key == 'ligar-colunas':
        right_column = shuffle([item['options'][item['correctIndex']] for item in selected], random)
        prepared = [
            (item, right_column, right_column.index(item['options'][item['correctIndex']]))
            for item in selected
        ]
    else:
        prepared = [(item, *_rotate_options(item, random)) for item in selected]
    return {
        **definition,
        'activityKey': activity_key,
        'contentVersion': CONTENT_VERSION,
        'publicPayload': {
            'activityKey': activity_key,
            'roundSize': round_size,
            'items': [
                {'itemId': item['itemId'], 'prompt': item['prompt'], 'options': list(options)}
                for item, options, _ in prepared
            ],
        },
        'answerKey': {
            'activityKey': activity_key,
            'answers': [
                {
                    'itemId': item['itemId'],
                    'correctIndex': correct_index,
                    'explanation': item['explanation'],
                    'sourceTitle': item['title'],
                    'sourceUrl': item['url'],
                }
                for item, _, correct_index in prepared
            ],
        },
    }


def score_workshop_activity_session(answer_key, submitted_answers):
    answers = prop(answer_key, 'answers')
    if not isinstance(answers, list) or not isinstance(submitted_answers, list):
        raise EngineError('Respostas da oficina inválidas.')
    submitted = {}
    for answer in submitted_answers:
        item_id = prop(answer, 'itemId')
        submitted[js_string(item_id if truthy(item_id) else '')] = js_number(prop(answer, 'answerIndex'))
    correct_answers = 0
    feedback = []
    for expected in answers:
        received = submitted.get(expected['itemId'])
        correct = received is not None and js_is_integer(received) and received == expected['correctIndex']
        if correct:
            correct_answers += 1
        feedback.append({
            'itemId': expected['itemId'],
            'correct': correct,
            'correctIndex': expected['correctIndex'],
            'explanation': expected.get('explanation'),
            'sourceTitle': expected.get('sourceTitle'),
            'sourceUrl': expected.get('sourceUrl'),
        })
    total = len(answers)
    score = js_round((correct_answers / total) * 100) if total else math.nan
    return {
        'score': as_int(score) if not (isinstance(score, float) and math.isnan(score)) else None,
        'correctAnswers': correct_answers,
        'wrongAnswers': total - correct_answers,
        'passed': True,
        'feedback': feedback,
    }
