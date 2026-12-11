"""Porte de functions/src/editorialValidation.js (validação do Estúdio editorial).

Mesmas mensagens e mesmas normalizações gravadas no conteúdo (URLs pelo
parser WHATWG de whatwg_url.py). Equivalência conferida por
core/tests/test_editorial_golden.py com saídas gravadas do JS.
"""
import json
import math
import re

from . import whatwg_url
from .js import UNDEFINED, EngineError, js_is_integer, js_number, js_string, member, nullish, prop, truthy

ACTIVITY_KEYS = {
    1: 'perigo-doce-quiz',
    2: 'custo-vicio',
    3: 'ilusao-dinheiro-caminhos-v1',
    4: 'engenharia-desejo-fato-fake-v1',
}
MATERIAL_STATUSES = {'available', 'pending'}
YOUTUBE_HOSTS = {'youtube.com', 'm.youtube.com', 'youtube-nocookie.com'}
ID_PATTERN = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
ITEM_ID_PATTERN = re.compile(r'^[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*$')
VIDEO_ID_PATTERN = re.compile(r'^[A-Za-z0-9_-]{6,32}$')
START_PATTERN = re.compile(r'^[0-9]{1,6}$')
# Espaços que o String.prototype.trim do JavaScript remove.
JS_WHITESPACE = '\t\n\x0b\x0c\r \xa0                　﻿'


def js_length(text):
    """String.length do JS: conta unidades UTF-16."""
    return sum(2 if ord(char) > 0xFFFF else 1 for char in text)


def js_trim(text):
    return text.strip(JS_WHITESPACE)


def _number_eq(left, right):
    """Number(a) !== Number(b) com NaN diferente de tudo."""
    a, b = js_number(left), js_number(right)
    if isinstance(a, float) and math.isnan(a) or isinstance(b, float) and math.isnan(b):
        return False
    return a == b


def clone_json(value):
    if value is UNDEFINED:
        serialized = None
    else:
        try:
            serialized = json.dumps(value, ensure_ascii=False, separators=(',', ':'), allow_nan=False)
        except (TypeError, ValueError) as error:
            raise EngineError('O conteúdo precisa estar em uma estrutura válida.') from error
    if not serialized or js_length(serialized) > 250_000:
        raise EngineError('O conteúdo excede o limite seguro de 250 KB.')
    return json.loads(serialized)


def _is_object(value):
    return isinstance(value, dict)


def require_object(value, message):
    if not _is_object(value):
        raise EngineError(message)
    return value


def require_array(value, message, minimum=0, maximum=100):
    if not isinstance(value, list) or len(value) < minimum or len(value) > maximum:
        raise EngineError(message)
    return value


def normalize_editorial_text(value, field, minimum=1, maximum=240):
    text = re.sub('[ \t]+', ' ', js_trim(value)) if isinstance(value, str) else ''
    if js_length(text) < minimum or js_length(text) > maximum:
        raise EngineError(f'{field} deve ter entre {minimum} e {maximum} caracteres.')
    return text


def require_id(value, field):
    identifier = normalize_editorial_text(value, field, 2, 96)
    if not ID_PATTERN.match(identifier):
        raise EngineError(f'{field} deve usar letras minúsculas, números e hífens.')
    return identifier


def require_https_url(value, field, optional=False):
    if optional and (nullish(value) or value == ''):
        return None
    url_text = normalize_editorial_text(value, field, 12, 2048)
    try:
        url = whatwg_url.parse(url_text)
    except whatwg_url.URLError as error:
        raise EngineError(f'{field} precisa ser uma URL válida.') from error
    if url.protocol != 'https:':
        raise EngineError(f'{field} precisa usar HTTPS.')
    return url.href()


def normalize_video_embed_url(value):
    normalized = require_https_url(value, 'vídeo.embedUrl')
    url = whatwg_url.parse(normalized)
    hostname = re.sub(r'^www\.', '', url.hostname.lower())
    segments = [segment for segment in url.pathname.split('/') if segment]
    video_id = None
    if hostname == 'youtu.be':
        video_id = segments[0] if segments else None
    elif hostname in YOUTUBE_HOSTS:
        if url.pathname == '/watch':
            video_id = url.search_param('v')
        else:
            kind = segments[0] if segments else None
            identifier = segments[1] if len(segments) > 1 else None
            if kind in ('embed', 'shorts', 'live'):
                video_id = identifier
    else:
        return normalized
    if not video_id or not VIDEO_ID_PATTERN.match(video_id):
        raise EngineError(
            'URL do vídeo do YouTube inválida. Cole o link de um vídeo, não de um canal ou playlist.',
        )
    embed = whatwg_url.parse(f'https://www.youtube-nocookie.com/embed/{video_id}')
    start = url.search_param('start')
    if start and START_PATTERN.match(start):
        embed.query = whatwg_url.serialize_form([('start', start)])
    return embed.href()


def _assert_unique_ids(items, field):
    seen = set()
    for item in items:
        identifier = normalize_editorial_text(prop(item, 'id'), f'{field}: identificador', 1, 96)
        if not ITEM_ID_PATTERN.match(identifier):
            raise EngineError(f'{field} possui identificador inválido.')
        if identifier in seen:
            raise EngineError(f'{field} possui identificadores repetidos.')
        seen.add(identifier)


def _validate_material(material, slot_name):
    item = require_object(material, f'Material {slot_name} inválido.')
    if prop(item, 'status') not in MATERIAL_STATUSES:
        raise EngineError(f'Status do material {slot_name} inválido.')
    normalize_editorial_text(prop(item, 'title'), f'Título de {slot_name}', 3, 160)
    normalize_editorial_text(prop(item, 'description'), f'Descrição de {slot_name}', 3, 500)
    if item['status'] == 'pending':
        return
    has_url = any(isinstance(value, str) and js_trim(value) for value in
                  (prop(item, 'embedUrl'), prop(item, 'documentUrl'), prop(item, 'sourceUrl')))
    sections = prop(item, 'sections')
    has_sections = isinstance(sections, list) and len(sections) > 0
    if not has_url and not has_sections:
        raise EngineError(f'O material {slot_name} precisa de URL ou seções.')
    for field in ('embedUrl', 'documentUrl', 'sourceUrl'):
        value = prop(item, field)
        if not truthy(value):
            continue
        item[field] = (
            normalize_video_embed_url(value) if field == 'embedUrl' and slot_name == 'vídeo'
            else require_https_url(value, f'{slot_name}.{field}')
        )
    if truthy(sections):
        for section in require_array(sections, f'{slot_name} possui seções inválidas.', 1, 10):
            normalize_editorial_text(prop(section, 'title'), 'Título da seção', 3, 120)
            normalize_editorial_text(prop(section, 'description'), 'Texto da seção', 10, 800)


def validate_learning_module_payload(raw_payload, expected_key, expected_phase):
    payload = clone_json(raw_payload)
    require_object(payload, 'Módulo de aprendizagem inválido.')
    if require_id(prop(payload, 'id'), 'ID do módulo') != expected_key:
        raise EngineError('O identificador do módulo não pode ser alterado.')
    if not _number_eq(prop(payload, 'phaseNumber'), expected_phase):
        raise EngineError('A fase do módulo não pode ser alterada.')
    normalize_editorial_text(prop(payload, 'title'), 'Título', 3, 140)
    normalize_editorial_text(prop(payload, 'description'), 'Descrição', 10, 600)
    slots = require_object(prop(payload, 'materialSlots'), 'Materiais inválidos.')
    _validate_material(prop(slots, 'video'), 'vídeo')
    if slots['video'].get('status') != 'available':
        raise EngineError('Cada módulo precisa de um vídeo publicado.')
    if js_number(expected_phase) > 0:
        _validate_material(prop(slots, 'slides'), 'slides')
        _validate_material(prop(slots, 'summary'), 'resumo')
    return payload


def _js_sorted_text(values):
    """[...].map(Number).sort().join(','): a ordenação padrão do JS é por texto."""
    return ','.join(sorted(js_string(value) for value in values))


def _validate_perigo_doce(payload):
    facts = require_array(prop(payload, 'knowledge'), 'O Perigo do Doce precisa de pelo menos cinco fatos.', 5, 40)
    _assert_unique_ids(facts, 'Base de fatos')
    for fact in facts:
        normalize_editorial_text(member(fact, 'topic'), 'Tema do fato', 3, 120)
        normalize_editorial_text(prop(fact, 'claim'), 'Afirmação', 20, 900)
        normalize_editorial_text(prop(fact, 'explanation'), 'Explicação', 20, 900)
        misconceptions = require_array(prop(fact, 'misconceptions'), 'Cada fato precisa de três equívocos.', 3, 6)
        for item in misconceptions:
            normalize_editorial_text(item, 'Equívoco', 10, 500)
        source = require_object(prop(fact, 'source'), 'Fonte do fato inválida.')
        normalize_editorial_text(prop(source, 'publisher'), 'Instituição', 2, 140)
        normalize_editorial_text(prop(source, 'title'), 'Título da fonte', 3, 220)
        require_https_url(prop(source, 'url'), 'URL da fonte')


def _validate_custo_vicio(payload):
    cases = require_array(prop(payload, 'cases'), 'O Custo do Vício precisa de pelo menos três personagens.', 3, 12)
    _assert_unique_ids(cases, 'Personagens')
    for case in cases:
        normalize_editorial_text(member(case, 'name'), 'Nome do personagem', 2, 60)
        normalize_editorial_text(prop(case, 'story'), 'História do personagem', 30, 1500)
        decisions = require_array(prop(case, 'decisions'), 'Cada personagem precisa de cinco decisões.', 5, 5)
        _assert_unique_ids(decisions, f"Decisões de {js_string(prop(case, 'name'))}")
        for decision in decisions:
            normalize_editorial_text(member(decision, 'question'), 'Pergunta da decisão', 10, 500)
            options = require_array(prop(decision, 'options'), 'Cada decisão precisa de três opções.', 3, 3)
            _assert_unique_ids(options, f"Opções de {js_string(prop(decision, 'id'))}")
            if _js_sorted_text(js_number(member(option, 'points')) for option in options) != '1,2,3':
                raise EngineError('Cada decisão deve usar os pesos 1, 2 e 3 uma vez.')
            for option in options:
                normalize_editorial_text(prop(option, 'label'), 'Texto da opção', 8, 500)
                normalize_editorial_text(prop(option, 'feedback'), 'Feedback da opção', 8, 700)


def _is_finite_number(value):
    number = js_number(value)
    return not (isinstance(number, float) and (math.isnan(number) or math.isinf(number)))


def _validate_ilusao_dinheiro(payload):
    decisions = require_array(prop(payload, 'decisions'), 'A Ilusão do Dinheiro precisa de seis decisões.', 6, 6)
    _assert_unique_ids(decisions, 'Decisões')
    if not _is_finite_number(prop(payload, 'initialBalance')):
        raise EngineError('Saldo inicial inválido.')
    for decision in decisions:
        normalize_editorial_text(member(decision, 'narrative'), 'Narrativa da decisão', 15, 900)
        choices = require_array(prop(decision, 'choices'), 'Cada decisão precisa de três caminhos.', 3, 3)
        _assert_unique_ids(choices, f"Caminhos de {js_string(prop(decision, 'id'))}")
        if _js_sorted_text(js_number(member(choice, 'analysisPoints')) for choice in choices) != '0,1,2':
            raise EngineError('Cada decisão deve usar análise 0, 1 e 2 uma vez.')
        for choice in choices:
            normalize_editorial_text(prop(choice, 'label'), 'Texto do caminho', 8, 500)
            normalize_editorial_text(prop(choice, 'consequence'), 'Consequência', 8, 700)
            delta = js_number(prop(choice, 'balanceDelta'))
            if not js_is_integer(delta) or abs(delta) > 10_000:
                raise EngineError('Variação de saldo inválida.')


def _validate_engenharia_desejo(payload):
    cards = require_array(prop(payload, 'cards'), 'A Engenharia do Desejo precisa de cards.', 6, 40)
    _assert_unique_ids(cards, 'Cards de publicidade')
    real = sum(1 for card in cards if member(card, 'classification') == 'REAL')
    invented = sum(1 for card in cards if member(card, 'classification') == 'INVENTED')
    if real < 3 or invented < 3:
        raise EngineError('A atividade precisa de três peças reais e três fictícias.')
    for card in cards:
        if card.get('classification') not in ('REAL', 'INVENTED'):
            raise EngineError('Classificação de publicidade inválida.')
        normalize_editorial_text(prop(card, 'title'), 'Título da publicidade', 3, 180)
        normalize_editorial_text(prop(card, 'scenario'), 'Cenário da publicidade', 20, 1200)
        normalize_editorial_text(prop(card, 'explanation'), 'Explicação da publicidade', 15, 1000)
        if card['classification'] == 'REAL':
            evidence = require_object(prop(card, 'evidence'), 'Peça real sem evidência.')
            require_https_url(prop(evidence, 'url'), 'URL da evidência')


def validate_activity_definition_payload(raw_payload, expected_key, expected_phase):
    payload = clone_json(raw_payload)
    require_object(payload, 'Definição de atividade inválida.')
    if require_id(prop(payload, 'id'), 'ID da atividade') != expected_key:
        raise EngineError('O identificador da atividade não pode ser alterado.')
    if not _number_eq(prop(payload, 'phaseNumber'), expected_phase):
        raise EngineError('A fase da atividade não pode ser alterada.')
    phase = js_number(expected_phase)
    if ACTIVITY_KEYS.get(phase) != expected_key:
        raise EngineError('Atividade incompatível com a fase.')
    validators = {1: _validate_perigo_doce, 2: _validate_custo_vicio, 3: _validate_ilusao_dinheiro, 4: _validate_engenharia_desejo}
    if phase not in validators:
        raise EngineError('Fase editorial inválida.')
    validators[phase](payload)
    return payload


def validate_editorial_payload(entity_type, raw_payload, key, phase_number):
    if entity_type == 'LEARNING_MODULE':
        return validate_learning_module_payload(raw_payload, key, phase_number)
    if entity_type == 'ACTIVITY_DEFINITION':
        return validate_activity_definition_payload(raw_payload, key, phase_number)
    raise EngineError('Tipo editorial inválido.')


def _collect_review_items(value, items):
    if isinstance(value, list):
        for item in value:
            _collect_review_items(item, items)
        return items
    if not isinstance(value, dict):
        return items
    if isinstance(value.get('review'), dict):
        items.append(value)
    for item in value.values():
        _collect_review_items(item, items)
    return items


def _review_source_url(item):
    source_url = prop(prop(item, 'source'), 'url')
    if nullish(source_url):
        source_url = prop(prop(item, 'evidence'), 'url')
    return None if nullish(source_url) else source_url


def validate_pedagogical_approval(raw_payload, *, entity_type, key, approved_research_reviews=()):
    payload = clone_json(raw_payload)
    for item in _collect_review_items(payload, []):
        item_id = normalize_editorial_text(prop(item, 'id'), 'Identificador do conteúdo revisado', 1, 96)
        review = item['review']
        if review.get('pedagogical') != 'teacher_approved':
            raise EngineError(f'O conteúdo {item_id} ainda não possui aprovação pedagógica do professor.')
        if review.get('technical') == 'project_created':
            continue
        if review.get('technical') != 'source_verified':
            raise EngineError(f'O conteúdo {item_id} possui revisão técnica inválida.')
        if entity_type != 'ACTIVITY_DEFINITION':
            raise EngineError('Uma fonte revisada precisa pertencer a uma atividade.')
        source_url = require_https_url(_review_source_url(item), f'Fonte revisada de {item_id}')
        claim = prop(item, 'claim')

        def matches(research):
            if not (
                prop(research, 'activityKey') == key
                and prop(research, 'factKey') == item_id
                and prop(research, 'status') == 'TEACHER_APPROVED'
                and truthy(prop(research, 'reviewedByUid'))
                and truthy(prop(research, 'reviewedAt'))
            ):
                return False
            if require_https_url(prop(research, 'sourceUrl'), f'Pesquisa aprovada de {item_id}') != source_url:
                return False
            if not truthy(claim):
                return True
            research_claim = prop(research, 'claim')
            if nullish(research_claim):
                return False
            return js_trim(research_claim) == js_trim(claim)

        if not any(matches(research) for research in approved_research_reviews):
            raise EngineError(f'O conteúdo {item_id} precisa estar vinculado a uma pesquisa aprovada pelo professor.')
    return payload


def activity_key_for_phase(phase_number):
    return ACTIVITY_KEYS.get(js_number(phase_number))
