"""SQL bruto copiado das operações do SQL Connect.

Ranking e painel usam DENSE_RANK, FILTER, GENERATE_SERIES e ROUND do
PostgreSQL. Reescrever no ORM mudaria arredondamentos e empates, então o SQL é
o mesmo e só roda no PostgreSQL. O próprio banco monta o JSON de cada linha
(row_to_json), o que mantém datas e UUIDs no mesmo formato da API Node.
"""
import json
import uuid
from datetime import date, datetime
from decimal import Decimal

from django.db import connection

from ..serializers import pg_timestamp


class PostgresRequired(RuntimeError):
    pass


# Último sucesso e última falha de SQL bruto, para /api/teacher/diagnostics
# (equivale a runtimeDiagnostics.sql da API Node).
DIAGNOSTICS = {'lastSuccessAt': None, 'lastFailure': None}


def _track(operation, run):
    from django.utils import timezone

    from ..serializers import iso
    try:
        result = run()
    except Exception as error:
        DIAGNOSTICS['lastFailure'] = {
            'operation': operation,
            'name': type(error).__name__[:80],
            'message': ' '.join(str(error).split())[:320],
            'at': iso(timezone.now()),
        }
        raise
    DIAGNOSTICS['lastSuccessAt'] = iso(timezone.now())
    return result


def _require_postgres():
    if connection.vendor != 'postgresql':
        raise PostgresRequired('Esta consulta só roda no PostgreSQL.')


def sorted_keys(value):
    """O SQL Connect devolve as chaves em ordem alfabética, inclusive em JSON
    aninhado. A ordem importa nas colunas do export.xlsx."""
    if isinstance(value, dict):
        return {key: sorted_keys(value[key]) for key in sorted(value)}
    if isinstance(value, list):
        return [sorted_keys(item) for item in value]
    return value


def select_rows(sql, params):
    _require_postgres()
    def run():
        with connection.cursor() as cursor:
            cursor.execute(f'SELECT row_to_json(result) FROM ({sql}) AS result', params)
            return [sorted_keys(row[0]) for row in cursor.fetchall()]
    return _track('select', run)


def select_first(sql, params):
    rows = select_rows(sql, params)
    return rows[0] if rows else None


def execute(sql, params):
    """Equivalente a `_execute`: devolve o número de linhas afetadas."""
    _require_postgres()

    def run():
        with connection.cursor() as cursor:
            cursor.execute(sql, params)
            return cursor.rowcount
    return _track('execute', run)


def _json_value(value):
    """Mesmo formato que o row_to_json do PostgreSQL daria ao valor."""
    if isinstance(value, datetime):
        return pg_timestamp(value)
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, uuid.UUID):
        return str(value)
    if isinstance(value, Decimal):
        return int(value) if value == value.to_integral_value() else float(value)
    return value


def execute_returning_first(sql, params):
    """Equivalente a `_executeReturningFirst` (INSERT/UPDATE/DELETE ... RETURNING).

    O SQL roda como está, sem ser embrulhado em outra CTE: o PostgreSQL não
    aceita um WITH com alteração dentro de outro WITH. Era isso que quebrava
    DeleteTeacherCompetitionPeriod no SQL Connect.
    """
    _require_postgres()

    def run():
        with connection.cursor() as cursor:
            cursor.execute(sql, params)
            row = cursor.fetchone() if cursor.description else None
            if row is None:
                return None
            names = [column.name for column in cursor.description]
            return sorted_keys({name: _json_value(value) for name, value in zip(names, row)})
    return _track('execute_returning', run)


def run_named(module, name, values, json_params=()):
    """Executa o SQL `name` de um módulo gerado, ligando os $N pelo nome da variável."""
    bound = {}
    for index, variable in enumerate(module.PARAMS[name], start=1):
        value = values[variable]
        bound[f'p{index}'] = json.dumps(value, ensure_ascii=False) if variable in json_params else value
    return getattr(module, name), bound
