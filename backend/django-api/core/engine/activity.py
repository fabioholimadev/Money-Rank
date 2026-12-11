"""Porte de functions/src/activityEngine.js (atividades das fases 1 a 4).

Mesmas regras, mesmas mensagens e a mesma ordem de sorteios. A equivalência
é conferida por core/tests/test_engine_golden.py com saídas gravadas do motor
JS (scripts/generate_engine_golden.mjs).
"""
import json
from pathlib import Path

from .js import (
    UNDEFINED,
    EngineError,
    clean,
    coalesce,
    js_is_integer,
    js_number,
    js_round,
    js_string,
    member,
    nullish,
    prop,
    shuffle,
    truthy,
)

ACTIVITY_IDS_BY_PHASE = {
    1: 'perigo-doce-quiz',
    2: 'custo-vicio',
    3: 'ilusao-dinheiro-caminhos-v1',
    4: 'engenharia-desejo-fato-fake-v1',
}
CHARACTER_NAMES = {
    'lara-consumo-social': 'Lara',
    'miguel-apostas': 'Miguel',
    'rafael-vape': 'Rafael',
}

# loadVersion e sourceHash de functions/src/generated/pedagogical-bank.json.
_META = json.loads((Path(__file__).parent / 'data' / 'bank_meta.json').read_text(encoding='utf-8'))
CONTENT_VERSION = _META['loadVersion']
SOURCE_HASH = _META['sourceHash']


def _require_list(value, message):
    if not isinstance(value, list):
        raise EngineError(message)
    return value


def _phase(value):
    number = js_number(value)
    return int(number) if js_is_integer(number) else number


def answer_map(answers, item_field, choice_field):
    normalized = {}
    for answer in _require_list(answers, 'Respostas inválidas.'):
        item_id = js_string(coalesce(prop(answer, item_field), '')).strip()
        choice_id = js_string(coalesce(prop(answer, choice_field), '')).strip().upper()
        if not item_id or not choice_id or item_id in normalized:
            raise EngineError('A atividade contém respostas ausentes ou duplicadas.')
        normalized[item_id] = choice_id
    return normalized


def public_item(item):
    payload = member(item, 'publicPayload')
    options = member(payload, 'options')
    if not isinstance(options, list):
        raise TypeError('options.map is not a function')
    result = {
        'id': member(item, 'itemId'),
        'itemId': member(item, 'itemId'),
        'prompt': prop(payload, 'prompt'),
        'difficulty': prop(item, 'difficulty'),
        'tags': prop(item, 'tags'),
        'options': [
            {'id': member(option, 'id'), 'label': member(option, 'label'), 'text': member(option, 'label')}
            for option in options
        ],
    }
    if truthy(prop(item, 'characterId')):
        result['characterId'] = item['characterId']
    if truthy(prop(item, 'stage')):
        result['stage'] = item['stage']
    if truthy(prop(payload, 'stageName')):
        result['stageName'] = payload['stageName']
    return result


def private_item(item):
    result = {
        'itemId': prop(item, 'itemId'),
        'difficulty': prop(item, 'difficulty'),
        'characterId': prop(item, 'characterId'),
        'stage': prop(item, 'stage'),
        'pathCondition': prop(item, 'pathCondition'),
        'tags': prop(item, 'tags'),
        # A fase 3 escolhe o próximo item no servidor depois de cada decisão.
        'publicPayload': prop(item, 'publicPayload'),
    }
    secret = prop(item, 'secretPayload')
    if isinstance(secret, dict):
        result.update(secret)
    return result


def _reset_cycle_if_exhausted(candidates, seen_ids):
    seen = set(seen_ids or [])
    return set() if all(item['itemId'] in seen for item in candidates) else seen


def _choose_quota(candidates, quota, seen_ids, random):
    seen = _reset_cycle_if_exhausted(candidates, seen_ids)
    chosen = []
    for difficulty, count in quota:
        pool = [item for item in candidates if item.get('difficulty') == difficulty]
        available = shuffle([item for item in pool if item['itemId'] not in seen], random)
        if len(available) < count:
            available = shuffle(pool, random)
        if len(available) < count:
            raise EngineError(f'Banco insuficiente para a dificuldade {difficulty}.')
        chosen.extend(available[:count])
    return shuffle(chosen, random)


def _tag(item, index):
    tags = member(item, 'tags')
    return tags[index] if isinstance(tags, list) and len(tags) > index else UNDEFINED


def _choose_engineering_cards(candidates, seen_ids, random):
    seen = _reset_cycle_if_exhausted(candidates, seen_ids)
    themes = shuffle(list(dict.fromkeys(_tag(item, 1) for item in candidates)), random)
    targets = [
        ('EASY', 'A'), ('EASY', 'A'),
        ('MEDIUM', 'A'), ('MEDIUM', 'A'),
        ('MEDIUM', 'B'), ('MEDIUM', 'B'),
        ('HARD', 'B'), ('HARD', 'B'),
    ]

    def attempt(allow_seen):
        assignments = shuffle(targets, random)
        chosen = []
        for index, theme in enumerate(themes):
            if index >= len(assignments):
                raise TypeError('undefined is not iterable')
            difficulty, correct_option_id = assignments[index]
            matches = shuffle([
                item for item in candidates
                if _tag(item, 1) == theme
                and item.get('difficulty') == difficulty
                and prop(member(item, 'secretPayload'), 'correctOptionId') == correct_option_id
                and (allow_seen or item['itemId'] not in seen)
            ], random)
            if not matches:
                return None
            chosen.append(matches[0])
        return shuffle(chosen, random)

    selected = attempt(False)
    if selected is None:
        selected = attempt(True)
    if not selected or len(selected) != 8:
        raise EngineError('O banco não permite uma rodada 2/4/2, 4 V/4 F e um card por tema.')
    return selected


def get_activity_definition(phase_number, items):
    activity_id = ACTIVITY_IDS_BY_PHASE.get(_phase(phase_number))
    if not activity_id or not items:
        raise EngineError('A fase informada não possui atividade autoritativa.')
    return activity_id, {'phaseNumber': _phase(phase_number), 'contentVersion': CONTENT_VERSION, 'items': items}


def build_static_session(phase_number, *, items, random, variant_id=None, seen_item_ids=()):
    """buildStaticSession com os itens ativos do banco (definition.items)."""
    activity_id, definition = get_activity_definition(phase_number, items)
    items = definition['items']
    phase = _phase(phase_number)
    seen_item_ids = list(seen_item_ids or [])

    if phase == 1:
        selected = _choose_quota(items, (('EASY', 2), ('MEDIUM', 2), ('HARD', 1)), seen_item_ids, random)
        public_payload = {'source': 'pedagogical-bank', 'questions': [public_item(item) for item in selected]}
    elif phase == 2:
        character_ids = list(dict.fromkeys(prop(item, 'characterId') for item in items))
        character_id = variant_id if truthy(variant_id) else shuffle(character_ids, random)[0]
        character_items = [item for item in items if prop(item, 'characterId') == character_id]
        if not character_items:
            raise EngineError('O personagem escolhido não existe.')
        selected = _choose_quota(
            character_items, (('EASY', 2), ('MEDIUM', 2), ('HARD', 2)), seen_item_ids, random,
        )
        public_payload = {
            'variantId': character_id,
            'caseData': {
                'id': character_id,
                'name': CHARACTER_NAMES.get(character_id, character_id) if isinstance(character_id, str) else character_id,
                'decisions': [
                    {
                        **public_item(item),
                        'narrative': prop(item['publicPayload'], 'prompt'),
                        'question': prop(item['publicPayload'], 'prompt'),
                    }
                    for item in selected
                ],
            },
        }
    elif phase == 3:
        stage_one = [item for item in items if prop(item, 'stage') == 1]
        seen = set(seen_item_ids)
        unseen = shuffle([item for item in stage_one if item['itemId'] not in seen], random)
        first = unseen[0] if unseen else UNDEFINED
        if nullish(first):
            shuffled = shuffle(stage_one, random)
            first = shuffled[0] if shuffled else UNDEFINED
        selected = [first]
        public_payload = {
            'mission': {
                'id': activity_id,
                'initialCredit': 100,
                'minCredit': 0,
                'maxCredit': 120,
                'currentStage': 1,
                'currentItem': public_item(first),
            },
        }
    elif phase == 4:
        selected = _choose_engineering_cards(items, seen_item_ids, random)
        public_payload = {
            'cardIds': [item['itemId'] for item in selected],
            'cards': [public_item(item) for item in selected],
        }
    else:
        raise EngineError('Fase autoritativa inválida.')

    answer_key = {
        'items': [private_item(item) for item in (items if phase == 3 else selected)],
        'selectedItemIds': [item['itemId'] for item in selected],
    }
    if phase == 3:
        answer_key['previouslySeenItemIds'] = list(seen_item_ids)
        answer_key['progress'] = {'stage': 1, 'credit': 100, 'answers': []}
    answer_key['sourceHash'] = SOURCE_HASH
    return clean({
        'activityId': activity_id,
        'variantId': public_payload['variantId'] if phase == 2 else None,
        'contentVersion': definition['contentVersion'],
        'publicPayload': public_payload,
        'answerKey': answer_key,
    })


def credit_band(credit):
    if credit < 40:
        return 'CRITICAL'
    if credit < 70:
        return 'ALERT'
    if credit < 100:
        return 'STABLE'
    return 'RESERVE'


def advance_ilusao_dinheiro_session(answer_key, answer, random):
    items = _require_list(prop(answer_key, 'items'), 'Gabarito dos caminhos inválido.')
    progress = coalesce(prop(answer_key, 'progress'), lambda: {'stage': 1, 'credit': 100, 'answers': []})
    stage = member(progress, 'stage')
    if stage < 1 or stage > 6:
        raise EngineError('A missão já foi finalizada.')
    item_id = js_string(coalesce(prop(answer, 'itemId'), lambda: coalesce(prop(answer, 'decisionId'), ''))).strip()
    choice_id = js_string(coalesce(prop(answer, 'choiceId'), '')).strip().upper()
    selected_item = next((item for item in items if prop(item, 'itemId') == item_id), None)
    selected_ids = member(answer_key, 'selectedItemIds')
    if selected_item is None or prop(selected_item, 'stage') != stage or item_id not in selected_ids:
        raise EngineError('A resposta não pertence à etapa atual da missão.')
    answers = member(progress, 'answers')
    previous = next((entry for entry in answers if prop(entry, 'decisionId') == item_id), None)
    if previous is not None:
        if previous.get('choiceId') != choice_id:
            raise EngineError('A etapa já foi respondida com outra escolha.')
        return {
            'answerKey': answer_key, 'completed': stage > 6, 'currentCredit': progress.get('credit'),
            'nextItem': None, 'idempotentReplay': True,
        }
    points = prop(member(selected_item, 'scores'), choice_id)
    delta = prop(member(selected_item, 'creditDeltas'), choice_id)
    if not js_is_integer(points) or not js_is_integer(delta):
        raise EngineError('Escolha inválida para esta etapa.')
    credit = max(0, min(120, progress['credit'] + delta))
    new_answers = [*answers, {'decisionId': item_id, 'choiceId': choice_id}]
    next_stage = stage + 1
    next_item = None
    selected_item_ids = list(selected_ids)
    if next_stage <= 6:
        band = credit_band(credit)
        candidates = [
            item for item in items
            if prop(item, 'stage') == next_stage and prop(item, 'pathCondition') == band
        ]
        seen = {*(coalesce(prop(answer_key, 'previouslySeenItemIds'), [])), *selected_item_ids}
        unseen = shuffle([item for item in candidates if item.get('itemId') not in seen], random)
        if unseen:
            next_item = unseen[0]
        else:
            shuffled = shuffle(candidates, random)
            next_item = shuffled[0] if shuffled else None
        if next_item is None:
            raise EngineError(f'Nenhum caminho disponível para a etapa {next_stage}.')
        selected_item_ids.append(next_item['itemId'])
    return clean({
        'answerKey': {
            **answer_key,
            'selectedItemIds': selected_item_ids,
            'progress': {'stage': next_stage, 'credit': credit, 'answers': new_answers},
        },
        'completed': next_stage > 6,
        'currentCredit': credit,
        'nextItem': public_item(next_item) if next_item is not None else None,
        'idempotentReplay': False,
    })


def _selected_private_items(answer_key):
    items = _require_list(prop(answer_key, 'items'), 'Gabarito da atividade inválido.')
    selected_ids = set(coalesce(prop(answer_key, 'selectedItemIds'), lambda: [prop(item, 'itemId') for item in items]))
    return [item for item in items if prop(item, 'itemId') in selected_ids]


def _result_from_correct_answers(correct_answers, total, passing):
    return {
        'score': js_round((correct_answers / total) * 100),
        'correctAnswers': correct_answers,
        'wrongAnswers': total - correct_answers,
        'passed': correct_answers >= passing,
    }


def _multiple_choice(answer_key, answers, item_field, total, passing, message, normalize=None):
    expected = _selected_private_items(answer_key)
    if normalize is not None:
        answers = normalize(answers)
    submitted = answer_map(answers, item_field, 'optionId')
    if len(expected) != total or len(submitted) != total:
        raise EngineError(message)
    correct = sum(1 for item in expected if submitted.get(item['itemId']) == prop(item, 'correctOptionId'))
    return clean({
        **_result_from_correct_answers(correct, total, passing),
        'feedback': [
            {
                'itemId': item['itemId'],
                'selectedOptionId': submitted.get(item['itemId'], UNDEFINED),
                'correctOptionId': prop(item, 'correctOptionId'),
                'explanation': prop(item, 'explanation'),
                'source': prop(item, 'source'),
            }
            for item in expected
        ],
    })


def _score_custo_vicio(answer_key, answers):
    expected = _selected_private_items(answer_key)
    submitted = answer_map(answers, 'decisionId', 'optionId')
    if len(expected) != 6 or len(submitted) != 6:
        raise EngineError('Analise as seis decisões antes de enviar.')
    reviewed = []
    for item in expected:
        option_id = submitted.get(item['itemId'], UNDEFINED)
        # item.scores[optionId]: sem `scores` o JS lança TypeError; sem a
        # resposta, a chave vira o texto "undefined".
        points = prop(member(item, 'scores'), js_string(option_id))
        if not js_is_integer(points):
            raise EngineError(f"Resposta inválida em {item['itemId']}.")
        feedback = prop(item, 'feedback')
        reviewed.append({
            'itemId': item['itemId'],
            'optionId': option_id,
            'points': points,
            'feedback': UNDEFINED if nullish(feedback) else prop(feedback, js_string(option_id)),
            'explanation': prop(item, 'explanation'),
        })
    total_points = sum(item['points'] for item in reviewed)
    return clean({
        'score': js_round((total_points / 18) * 100),
        'totalPoints': total_points,
        'maximumPoints': 18,
        'correctAnswers': sum(1 for item in reviewed if item['points'] == 3),
        'wrongAnswers': sum(1 for item in reviewed if item['points'] < 3),
        'passed': total_points >= 11,
        'feedback': reviewed,
    })


def _ilusao_ending(credit, quality):
    if credit < 30 or quality < 40:
        return 'ENDIVIDAMENTO'
    if credit >= 80 and quality >= 70:
        return 'EQUILIBRIO'
    if credit >= 50 and quality >= 60:
        return 'RECUPERACAO'
    return 'FRAGILIDADE'


def _score_ilusao_dinheiro(answer_key, answers):
    all_items = _require_list(prop(answer_key, 'items'), 'Gabarito dos caminhos inválido.')
    submitted = answer_map(answers, 'decisionId', 'choiceId')
    if len(submitted) != 6:
        raise EngineError('Tome as seis decisões antes de enviar.')
    credit = 100
    quality_points = 0
    reviewed = []
    selected_ids = []
    for stage in range(1, 7):
        expected_condition = None if stage == 1 else credit_band(credit)
        candidates = [
            item for item in all_items
            if prop(item, 'stage') == stage and (stage == 1 or prop(item, 'pathCondition') == expected_condition)
        ]
        selected = next((item for item in candidates if prop(item, 'itemId') in submitted), None)
        if selected is None:
            raise EngineError(f'A resposta da etapa {stage} não corresponde ao caminho de crédito.')
        choice_id = submitted[selected['itemId']]
        points = prop(member(selected, 'scores'), choice_id)
        delta = prop(member(selected, 'creditDeltas'), choice_id)
        if not js_is_integer(points) or not js_is_integer(delta):
            raise EngineError(f"Resposta inválida em {selected['itemId']}.")
        credit_before = credit
        credit = max(0, min(120, credit + delta))
        quality_points += points
        selected_ids.append(selected['itemId'])
        reviewed.append({
            'itemId': selected['itemId'],
            'choiceId': choice_id,
            'points': points,
            'creditBefore': credit_before,
            'creditAfter': credit,
            'explanation': prop(selected, 'explanation'),
        })
    quality = js_round((quality_points / 18) * 100)
    credit_score = js_round((min(credit, 100) / 100) * 100)
    score = js_round(quality * 0.7 + credit_score * 0.3)
    return clean({
        'score': score,
        'quality': quality,
        'creditScore': credit_score,
        'finalCredit': credit,
        'ending': _ilusao_ending(credit, quality),
        'correctAnswers': sum(1 for item in reviewed if item['points'] >= 2),
        'wrongAnswers': sum(1 for item in reviewed if item['points'] < 2),
        'passed': score >= 60,
        'selectedItemIds': selected_ids,
        'feedback': reviewed,
    })


def _normalize_cards(answers):
    normalized = []
    for answer in _require_list(answers, 'Respostas inválidas.'):
        card_id = member(answer, 'cardId')
        classification = prop(answer, 'selectedClassification')
        fallback = 'A' if classification == 'REAL' else 'B' if classification == 'INVENTED' else ''
        normalized.append({'cardId': card_id, 'optionId': coalesce(prop(answer, 'optionId'), fallback)})
    return normalized


def score_activity_session(phase_number, answer_key, answers):
    phase = _phase(phase_number)
    if phase == 1:
        return _multiple_choice(answer_key, answers, 'questionId', 5, 3, 'Responda as cinco questões antes de enviar.')
    if phase == 2:
        return _score_custo_vicio(answer_key, answers)
    if phase == 3:
        return _score_ilusao_dinheiro(answer_key, answers)
    if phase == 4:
        return _multiple_choice(
            answer_key, answers, 'cardId', 8, 5, 'Classifique os oito cards antes de enviar.', normalize=_normalize_cards,
        )
    raise EngineError('Sessão de atividade inválida.')
