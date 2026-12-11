"""Gera e confere o DDL de base do esquema (fase 6 da migração).

    python scripts/dump_schema.py            # grava core/migrations/baseline_schema.sql
    python scripts/dump_schema.py --check    # só confere, sem gravar

Lê o schema `public` do banco em DATABASE_URL (por padrão, o emulador),
grava o DDL e confere que ele recria exatamente o mesmo schema: aplica o DDL
num schema temporário, compara as assinaturas e desfaz tudo.

Antes da troca em produção, rode com DATABASE_URL apontando para o banco de
produção (só leitura) e `--check`: se o esquema de produção divergir do DDL de
base, o script mostra as diferenças.
"""
import os
import sys
from pathlib import Path

import psycopg

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from core.schema_signature import baseline_ddl, diff, signature  # noqa: E402

DATABASE_URL = os.environ.get('DATABASE_URL', 'postgresql://postgres@127.0.0.1:5432/money-rank-db')
BASELINE = ROOT / 'core' / 'migrations' / 'baseline_schema.sql'
CHECK_SCHEMA = 'baseline_check'


def main():
    check_only = '--check' in sys.argv
    with psycopg.connect(DATABASE_URL, prepare_threshold=None) as conn:
        with conn.cursor() as cursor:
            live = signature(cursor)
            generated = baseline_ddl(cursor)
        if not check_only:
            BASELINE.write_text(generated, encoding='utf-8')
            print(f'gravado {BASELINE.relative_to(ROOT)} ({len(generated.splitlines())} linhas)')
        ddl = BASELINE.read_text(encoding='utf-8')
        # Aplica o DDL num schema vazio, dentro de uma transação desfeita no fim.
        with conn.transaction(force_rollback=True), conn.cursor() as cursor:
            cursor.execute(f'CREATE SCHEMA {CHECK_SCHEMA}')
            cursor.execute(f'SET LOCAL search_path TO {CHECK_SCHEMA}, public')
            cursor.execute(ddl)
            rebuilt = signature(cursor, CHECK_SCHEMA)
    problems = diff(live, rebuilt)
    counts = {section: len(live[section]) for section in live}
    print('schema atual:', counts)
    if problems:
        for section, detail in problems.items():
            print(f'DIFERENÇA em {section}:')
            for side, items in detail.items():
                for item in items[:20]:
                    print(f'  {side}: {item}')
        print('RESULTADO: o DDL de base NÃO recria o schema atual')
        return 1
    print('RESULTADO: o DDL de base recria exatamente o schema atual')
    return 0


if __name__ == '__main__':
    sys.exit(main())
