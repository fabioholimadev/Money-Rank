"""Semântica do JavaScript que o motor de atividades usa.

O motor foi portado de functions/src; estas funções reproduzem as conversões
do JS (String(), Number(), Math.round, Number.isInteger, verdade/falso e
`undefined`) para que o resultado seja o mesmo da API Node com as mesmas
entradas.
"""
import math
import re

# Gramática de Number("...") do JavaScript (sem "_", ao contrário do float()).
DECIMAL_LITERAL = re.compile(r'^[+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$')
RADIX_LITERAL = re.compile(r'^0(?:[xX][0-9a-fA-F]+|[oO][0-7]+|[bB][01]+)$')
REFUSAL_PREFIXES = ('O ', 'A ', 'Um ')


class EngineError(Exception):
    """Equivale ao `throw new Error(mensagem)` do motor JS.

    A API Node responde 409 `operation_refused` quando a mensagem começa com
    "O ", "A " ou "Um "; as demais viram 500. core.errors faz o mesmo.
    """

    @property
    def message(self):
        return str(self.args[0]) if self.args else ''


class _Undefined:
    """`undefined` do JS: a chave some do JSON, ao contrário de null."""

    def __repr__(self):
        return 'undefined'

    def __bool__(self):
        return False


UNDEFINED = _Undefined()


def prop(value, key):
    """value?.[key]: UNDEFINED quando o objeto não tem a chave."""
    if isinstance(value, dict):
        return value.get(key, UNDEFINED)
    return UNDEFINED


def member(value, key):
    """value.key: TypeError quando value é null/undefined, como no JS."""
    if value is None or value is UNDEFINED:
        raise TypeError(f"Cannot read properties of {value!r} (reading '{key}')")
    return prop(value, key)


def nullish(value):
    return value is None or value is UNDEFINED


def coalesce(value, fallback):
    """value ?? fallback (fallback pode ser uma função, avaliada só se preciso)."""
    if nullish(value):
        return fallback() if callable(fallback) else fallback
    return value


def truthy(value):
    if value is None or value is UNDEFINED or value is False:
        return False
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return value != 0 and not (isinstance(value, float) and math.isnan(value))
    if isinstance(value, str):
        return value != ''
    return True  # objetos e listas, mesmo vazios, são verdadeiros no JS


def clean(value):
    """Remove as chaves com UNDEFINED, como faz o JSON.stringify."""
    if isinstance(value, dict):
        return {key: clean(item) for key, item in value.items() if item is not UNDEFINED}
    if isinstance(value, list):
        return [None if item is UNDEFINED else clean(item) for item in value]
    return value


def js_round(value):
    """Math.round: empate arredonda para cima (o round do Python vai para o par)."""
    floor = math.floor(value)
    return floor + 1 if value - floor >= 0.5 else floor


def _number_text(value):
    if isinstance(value, float):
        if math.isnan(value):
            return 'NaN'
        if math.isinf(value):
            return 'Infinity' if value > 0 else '-Infinity'
        if value.is_integer() and abs(value) < 1e21:
            return str(int(value))
        return repr(value)
    return str(value)


def js_string(value):
    """String(value) para valores vindos de JSON."""
    if value is UNDEFINED:
        return 'undefined'
    if value is None:
        return 'null'
    if value is True:
        return 'true'
    if value is False:
        return 'false'
    if isinstance(value, (int, float)):
        return _number_text(value)
    if isinstance(value, dict):
        return '[object Object]'
    if isinstance(value, list):
        return ','.join('' if nullish(item) else js_string(item) for item in value)
    return str(value)


def js_number(value):
    """Number(value) para valores vindos de JSON."""
    if value is UNDEFINED:
        return math.nan
    if value is None or value is False:
        return 0
    if value is True:
        return 1
    if isinstance(value, (int, float)):
        return value
    if isinstance(value, str):
        text = value.strip()
        if text == '':
            return 0
        if RADIX_LITERAL.match(text):
            return int(text, 0)
        if text in {'Infinity', '+Infinity'}:
            return math.inf
        if text == '-Infinity':
            return -math.inf
        if not DECIMAL_LITERAL.match(text):
            return math.nan
        number = float(text)
        return int(number) if number.is_integer() else number
    if isinstance(value, list):
        if not value:
            return 0
        if len(value) == 1:
            return js_number(js_string(value[0]))
        return math.nan
    return math.nan


def js_is_integer(value):
    """Number.isInteger: booleanos e textos não contam."""
    if isinstance(value, bool):
        return False
    if isinstance(value, int):
        return True
    return isinstance(value, float) and math.isfinite(value) and value.is_integer()


def as_int(value):
    """Número inteiro vindo do JS (2.0 → 2) para devolver no JSON."""
    return int(value) if js_is_integer(value) else value


def shuffle(values, random):
    """Fisher-Yates idêntico ao do motor JS (consome os mesmos sorteios)."""
    result = list(values)
    for index in range(len(result) - 1, 0, -1):
        target = math.floor(random() * (index + 1))
        result[index], result[target] = result[target], result[index]
    return result
