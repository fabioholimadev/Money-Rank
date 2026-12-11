"""Porte de functions/src/competitionPeriod.js e normalizeTestDuration (testRun.js).

Os erros usam EngineError com as mesmas mensagens: começam com "O ", "A " ou
"Um ", então viram 409 `operation_refused`, como na API Node.
"""
import re

from .activity_access import parse_js_date
from .engine.js import UNDEFINED, EngineError, coalesce, js_is_integer, js_number, js_string, prop

INITIAL_STATUSES = ('DRAFT', 'SCHEDULED')
MUTABLE_STATUSES = ('DRAFT', 'SCHEDULED', 'ACTIVE', 'PAUSED', 'CLOSED')
DEFAULT_TEST_DURATION_MINUTES = 60
MIN_TEST_DURATION_MINUTES = 5
MAX_TEST_DURATION_MINUTES = 120


def normalize_uuid(value):
    compact = js_string(coalesce(value, '')).strip().replace('-', '').lower()
    if not re.fullmatch(r'[0-9a-f]{32}', compact):
        raise EngineError('O período informado é inválido.')
    return f'{compact[:8]}-{compact[8:12]}-{compact[12:16]}-{compact[16:20]}-{compact[20:]}'


def normalize_name(value):
    name = ' '.join(value.split()) if isinstance(value, str) else ''
    if len(name) < 3 or len(name) > 80:
        raise EngineError('O nome do período deve ter entre 3 e 80 caracteres.')
    return name


def normalize_timestamp(value, field):
    text = value.strip() if isinstance(value, str) else ''
    parsed = parse_js_date(text) if text else None
    if parsed is None:
        raise EngineError(f'{field} precisa ser uma data e hora válida.')
    # toISOString() guarda só milissegundos.
    return parsed.replace(microsecond=parsed.microsecond // 1000 * 1000)


def normalize_window(data):
    starts_at = normalize_timestamp(prop(data, 'startsAt'), 'O início')
    ends_at = normalize_timestamp(prop(data, 'endsAt'), 'O fim')
    if starts_at >= ends_at:
        raise EngineError('O fim do período precisa ser posterior ao início.')
    return {'startsAt': starts_at, 'endsAt': ends_at}


def normalize_create_input(data):
    status = js_string(coalesce(prop(data, 'status'), 'DRAFT')).strip().upper()
    if status not in INITIAL_STATUSES:
        raise EngineError('Um novo período deve iniciar como DRAFT ou SCHEDULED.')
    return {'name': normalize_name(prop(data, 'name')), **normalize_window(data), 'status': status}


def normalize_update_input(data):
    return {
        'periodId': normalize_uuid(prop(data, 'periodId')),
        'name': normalize_name(prop(data, 'name')),
        **normalize_window(data),
    }


def normalize_status_input(data):
    status = js_string(coalesce(prop(data, 'status'), '')).strip().upper()
    if status not in MUTABLE_STATUSES:
        raise EngineError('O status solicitado para o período é inválido.')
    return {'periodId': normalize_uuid(prop(data, 'periodId')), 'status': status}


def normalize_delete_input(data):
    return {'periodId': normalize_uuid(prop(data, 'periodId'))}


def normalize_test_duration(value):
    if value is None or value is UNDEFINED or value == '':
        duration = DEFAULT_TEST_DURATION_MINUTES
    else:
        duration = js_number(value)
    if not js_is_integer(duration) or duration < MIN_TEST_DURATION_MINUTES or duration > MAX_TEST_DURATION_MINUTES:
        raise EngineError(
            f'A duração do teste deve estar entre {MIN_TEST_DURATION_MINUTES} e {MAX_TEST_DURATION_MINUTES} minutos.',
        )
    return int(duration)
