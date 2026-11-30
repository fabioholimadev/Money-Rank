import os

from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'core'
    verbose_name = 'Money Rank'

    def ready(self):
        # Só para conferências locais (scripts/check_schema_ownership.py): o
        # PGlite do emulador ignora o search_path enviado na conexão.
        search_path = os.environ.get('MONEYRANK_DB_SEARCH_PATH')
        if search_path:
            from django.db.backends.signals import connection_created

            def set_search_path(sender, connection, **kwargs):
                if connection.vendor == 'postgresql':
                    with connection.cursor() as cursor:
                        cursor.execute(f'SET search_path TO {search_path}')

            connection_created.connect(set_search_path, weak=False)
