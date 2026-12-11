"""Cria as views do Power BI num banco local, consulta cada uma e desfaz tudo.

    $env:DATABASE_URL = "postgresql://postgres@127.0.0.1:5432/money-rank-db"
    .venv\\Scripts\\python scripts\\check_powerbi_views.py
"""
import os
import re
from pathlib import Path

import psycopg

url = os.environ.get('DATABASE_URL', '')
if not any(host in url for host in ('127.0.0.1', 'localhost', '@dataconnect', '@postgres')):
    raise SystemExit('Defina DATABASE_URL apontando para um banco local.')

sql = (Path(__file__).resolve().parent.parent / 'powerbi' / 'analytics_views.sql').read_text(encoding='utf-8')
views = re.findall(r'CREATE OR REPLACE VIEW (analytics\.\w+)', sql)

with psycopg.connect(url) as connection:
    with connection.cursor() as cursor:
        cursor.execute(sql)
        for view in views:
            cursor.execute(f'SELECT COUNT(*) FROM {view}')
            print(f'{view}: {cursor.fetchone()[0]} linhas')
    connection.rollback()
print(f'{len(views)} views válidas; alterações desfeitas.')
