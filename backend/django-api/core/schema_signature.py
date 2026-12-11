"""Assinatura e DDL de um schema do PostgreSQL, lidos do catálogo.

Usado para a troca de dono do esquema (fase 6):
- `baseline_ddl` gera o DDL exato do schema atual (feito pelo SQL Connect),
  gravado em core/migrations/baseline_schema.sql;
- `signature` resume tipos, colunas, padrões, restrições e índices, para
  conferir que o DDL aplicado num schema vazio recria o mesmo banco.
"""

ENUMS = """
SELECT t.typname, array_agg(e.enumlabel ORDER BY e.enumsortorder)
FROM pg_type t
JOIN pg_enum e ON e.enumtypid = t.oid
JOIN pg_namespace n ON n.oid = t.typnamespace
WHERE n.nspname = %(schema)s
GROUP BY t.typname
ORDER BY t.typname
"""

TABLES = """
SELECT c.relname
FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = %(schema)s AND c.relkind = 'r'
ORDER BY c.relname
"""

COLUMNS = """
SELECT c.relname, a.attnum, a.attname, format_type(a.atttypid, a.atttypmod), a.attnotnull,
       pg_get_expr(d.adbin, d.adrelid)
FROM pg_attribute a
JOIN pg_class c ON c.oid = a.attrelid
JOIN pg_namespace n ON n.oid = c.relnamespace
LEFT JOIN pg_attrdef d ON d.adrelid = a.attrelid AND d.adnum = a.attnum
WHERE n.nspname = %(schema)s AND c.relkind = 'r' AND a.attnum > 0 AND NOT a.attisdropped
ORDER BY c.relname, a.attnum
"""

CONSTRAINTS = """
SELECT c.relname, con.conname, con.contype, pg_get_constraintdef(con.oid)
FROM pg_constraint con
JOIN pg_class c ON c.oid = con.conrelid
JOIN pg_namespace n ON n.oid = c.relnamespace
WHERE n.nspname = %(schema)s
ORDER BY c.relname, CASE con.contype WHEN 'p' THEN 0 WHEN 'u' THEN 1 WHEN 'c' THEN 2 ELSE 3 END, con.conname
"""

INDEXES = """
SELECT t.relname, i.relname, pg_get_indexdef(i.oid)
FROM pg_index x
JOIN pg_class i ON i.oid = x.indexrelid
JOIN pg_class t ON t.oid = x.indrelid
JOIN pg_namespace n ON n.oid = t.relnamespace
WHERE n.nspname = %(schema)s
  AND NOT EXISTS (SELECT 1 FROM pg_constraint con WHERE con.conindid = x.indexrelid AND con.contype IN ('p', 'u', 'x'))
ORDER BY t.relname, i.relname
"""


def _rows(cursor, sql, schema):
    cursor.execute(sql, {'schema': schema})
    return cursor.fetchall()


def _quote(name):
    return '"' + name.replace('"', '""') + '"'


def signature(cursor, schema='public'):
    """Resumo comparável do schema (sem OIDs nem nomes de schema)."""
    def strip(text):
        return None if text is None else text.replace(f'{schema}.', '')

    return {
        'enums': [(name, list(labels)) for name, labels in _rows(cursor, ENUMS, schema)],
        'columns': [
            (table, name, strip(kind), not_null, strip(default))
            for table, _, name, kind, not_null, default in _rows(cursor, COLUMNS, schema)
        ],
        'constraints': [(table, name, kind, strip(definition)) for table, name, kind, definition in _rows(cursor, CONSTRAINTS, schema)],
        'indexes': [
            (table, name, strip(definition).replace(f'ON {table} ', 'ON ').replace(f'ON ONLY {table} ', 'ON ONLY '))
            for table, name, definition in _rows(cursor, INDEXES, schema)
        ],
    }


def baseline_ddl(cursor, schema='public'):
    """DDL que recria o schema: extensão, enums, tabelas, restrições e índices."""
    lines = [
        '-- Esquema do Money Rank criado pelo SQL Connect (dataconnect/schema/schema.gql).',
        '-- Gerado por backend/django-api/scripts/dump_schema.py; não editar à mão.',
        'CREATE EXTENSION IF NOT EXISTS "uuid-ossp";',
        '',
    ]
    for name, labels in _rows(cursor, ENUMS, schema):
        values = ', '.join("'" + label.replace("'", "''") + "'" for label in labels)
        lines.append(f'CREATE TYPE {_quote(name)} AS ENUM ({values});')
    lines.append('')
    columns = {}
    for table, _, name, kind, not_null, default in _rows(cursor, COLUMNS, schema):
        definition = f'  {_quote(name)} {kind.replace(f"{schema}.", "")}'
        if default is not None:
            definition += f' DEFAULT {default.replace(f"{schema}.", "")}'
        if not_null:
            definition += ' NOT NULL'
        columns.setdefault(table, []).append(definition)
    for (table,) in _rows(cursor, TABLES, schema):
        lines.append(f'CREATE TABLE {_quote(table)} (\n' + ',\n'.join(columns.get(table, [])) + '\n);')
    lines.append('')
    foreign = []
    for table, name, kind, definition in _rows(cursor, CONSTRAINTS, schema):
        statement = f'ALTER TABLE {_quote(table)} ADD CONSTRAINT {_quote(name)} {definition.replace(f"{schema}.", "")};'
        (foreign if kind == 'f' else lines).append(statement)
    lines.append('')
    lines.extend(foreign)
    lines.append('')
    for _, _, definition in _rows(cursor, INDEXES, schema):
        lines.append(definition.replace(f' {schema}.', ' ') + ';')
    return '\n'.join(lines).rstrip() + '\n'


def diff(left, right):
    """Diferenças entre duas assinaturas, por seção."""
    problems = {}
    for section in ('enums', 'columns', 'constraints', 'indexes'):
        a, b = set(map(repr, left[section])), set(map(repr, right[section]))
        if a != b:
            problems[section] = {'só no primeiro': sorted(a - b), 'só no segundo': sorted(b - a)}
    return problems
