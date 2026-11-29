"""SQL bruto copiado das operações do SQL Connect.

Ranking e painel usam DENSE_RANK, FILTER, GENERATE_SERIES e ROUND do
PostgreSQL. Reescrever no ORM mudaria arredondamentos e empates, então o SQL é
o mesmo e só roda no PostgreSQL. O próprio banco monta o JSON de cada linha
(row_to_json), o que mantém datas e UUIDs no mesmo formato da API Node.
"""
from django.db import connection


class PostgresRequired(RuntimeError):
    pass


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
    with connection.cursor() as cursor:
        cursor.execute(f'SELECT row_to_json(result) FROM ({sql}) AS result', params)
        return [sorted_keys(row[0]) for row in cursor.fetchall()]


def select_first(sql, params):
    rows = select_rows(sql, params)
    return rows[0] if rows else None


def execute(sql, params):
    """Equivalente a `_execute`: devolve o número de linhas afetadas."""
    _require_postgres()
    with connection.cursor() as cursor:
        cursor.execute(sql, params)
        return cursor.rowcount


def execute_returning_first(sql, params):
    """Equivalente a `_executeReturningFirst` (INSERT/UPDATE ... RETURNING)."""
    _require_postgres()
    with connection.cursor() as cursor:
        cursor.execute(f'WITH result AS ({sql}) SELECT row_to_json(result) FROM result', params)
        row = cursor.fetchone()
        return sorted_keys(row[0]) if row else None
