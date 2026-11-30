"""Confere a troca de dono do esquema (fase 6) no PostgreSQL.

    python scripts/check_schema_ownership.py

1. Modelos x banco: cada campo de cada modelo tem a coluna com o mesmo nome,
   tipo, tamanho e nulidade no schema `public`, e nenhuma coluna do banco
   fica fora dos modelos.
2. Migrações x banco: roda `migrate` num schema vazio (search_path próprio)
   e compara a assinatura das tabelas do Money Rank com a do schema `public`.
   No fim, apaga o schema temporário.

Usa DATABASE_URL (padrão: emulador local). Não altera o schema `public`.
"""
import os
import subprocess
import sys
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')
os.environ['DATABASE_URL'] = DATABASE_URL
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneyrank.settings')
CHECK_SCHEMA = 'django_migration_check'

import django  # noqa: E402

django.setup()

from django.apps import apps  # noqa: E402
from django.db import connection  # noqa: E402

from core.models import FixedCharField  # noqa: E402
from core.schema_signature import diff, signature  # noqa: E402

DJANGO_TABLES = ('django_', 'auth_')


def expected_type(field):
    internal = field.get_internal_type()
    if hasattr(field, 'enum_type'):
        return field.enum_type
    if isinstance(field, FixedCharField):
        return f'character({field.max_length})'
    if internal == 'ForeignKey' or internal == 'OneToOneField':
        return expected_type(field.target_field)
    if internal == 'CharField':
        return f'character varying({field.max_length})'
    if internal == 'ArrayField':
        return f'{expected_type(field.base_field)}[]'
    return {
        'TextField': 'text',
        'IntegerField': 'integer',
        'BigIntegerField': 'bigint',
        'BooleanField': 'boolean',
        'DateTimeField': 'timestamp with time zone',
        'DateField': 'date',
        'UUIDField': 'uuid',
        'JSONField': 'jsonb',
    }.get(internal, internal)


def check_models(cursor):
    cursor.execute("""
        SELECT c.relname, a.attname, format_type(a.atttypid, a.atttypmod), a.attnotnull
        FROM pg_attribute a JOIN pg_class c ON c.oid = a.attrelid JOIN pg_namespace n ON n.oid = c.relnamespace
        WHERE n.nspname = 'public' AND c.relkind = 'r' AND a.attnum > 0 AND NOT a.attisdropped
    """)
    columns = {}
    for table, name, kind, not_null in cursor.fetchall():
        columns.setdefault(table, {})[name] = (kind, not_null)
    problems = []
    seen_tables = set()
    for model in apps.get_app_config('core').get_models():
        table = model._meta.db_table
        seen_tables.add(table)
        if table not in columns:
            problems.append(f'{model.__name__}: tabela {table} não existe')
            continue
        model_columns = set()
        for field in model._meta.concrete_fields:
            if field.column is None:
                continue
            model_columns.add(field.column)
            if field.column not in columns[table]:
                problems.append(f'{table}.{field.column}: coluna não existe no banco')
                continue
            kind, not_null = columns[table][field.column]
            if kind != expected_type(field):
                problems.append(f'{table}.{field.column}: banco {kind}, modelo {expected_type(field)}')
            if not_null == field.null and not field.primary_key:
                problems.append(f'{table}.{field.column}: banco NOT NULL={not_null}, modelo null={field.null}')
        for extra in sorted(set(columns[table]) - model_columns):
            problems.append(f'{table}.{extra}: coluna do banco sem campo no modelo')
    for table in sorted(set(columns) - seen_tables):
        if not table.startswith(DJANGO_TABLES):
            problems.append(f'{table}: tabela do banco sem modelo')
    return problems, len(seen_tables)


def public_tables(conn):
    return {row[0] for row in conn.execute(
        "SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'").fetchall()}


def check_migrations():
    with psycopg.connect(DATABASE_URL, autocommit=True, prepare_threshold=None) as conn:
        public_before = public_tables(conn)
        conn.execute(f'DROP SCHEMA IF EXISTS {CHECK_SCHEMA} CASCADE')
        conn.execute(f'CREATE SCHEMA {CHECK_SCHEMA}')
        try:
            # O PGlite ignora o search_path da conexão; core/apps.py o define
            # logo depois de conectar quando MONEYRANK_DB_SEARCH_PATH existe.
            env = {**os.environ, 'MONEYRANK_DB_SEARCH_PATH': f'{CHECK_SCHEMA}, public', 'DJANGO_CONN_MAX_AGE': '0'}
            result = subprocess.run(
                [sys.executable, 'manage.py', 'migrate', '--noinput'],
                cwd=ROOT, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace',
            )
            created_in_public = public_tables(conn) - public_before
            if created_in_public:
                return [f'ABORTADO: o migrate criou tabelas em public: {sorted(created_in_public)}'], None
            if result.returncode != 0:
                return [f'migrate falhou: {result.stderr[-1500:]}'], None
            with conn.cursor() as cursor:
                live = signature(cursor, 'public')
                migrated = signature(cursor, CHECK_SCHEMA)
                cursor.execute(
                    "SELECT app, name FROM %s.django_migrations WHERE app = 'core' ORDER BY id" % CHECK_SCHEMA,
                )
                applied = cursor.fetchall()
        finally:
            conn.execute(f'DROP SCHEMA IF EXISTS {CHECK_SCHEMA} CASCADE')

    def only_money_rank(sig):
        return {
            section: [item for item in items if not str(item[0]).startswith(DJANGO_TABLES)]
            for section, items in sig.items()
        }

    problems = diff(only_money_rank(live), only_money_rank(migrated))
    return [f'{section}: {detail}' for section, detail in problems.items()], applied


def main():
    with connection.cursor() as cursor:
        model_problems, tables = check_models(cursor.cursor)
    print(f'modelos x banco: {tables} tabelas conferidas')
    for problem in model_problems:
        print('  DIFERENÇA', problem)
    migration_problems, applied = check_migrations()
    print(f'migrações aplicadas no schema vazio: {applied}')
    for problem in migration_problems:
        print('  DIFERENÇA', problem[:3000])
    ok = not model_problems and not migration_problems
    print('RESULTADO:', 'esquema do Django igual ao do SQL Connect' if ok else 'diferenças encontradas')
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
