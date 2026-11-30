"""Operação da migração de base do esquema (core/migrations/0001_baseline.py).

O estado dos modelos vem dos CreateModel gerados pelo Django. O banco:
- no PostgreSQL, é criado pelo DDL exato do esquema do SQL Connect
  (core/migrations/baseline_schema.sql), com os mesmos tipos enum, padrões,
  restrições e índices;
- em outros bancos (SQLite dos testes), é criado a partir do estado dos modelos.

Em um banco que já tem o esquema (produção, emulador), a migração é marcada
como aplicada com `python manage.py migrate core 0001 --fake`.
"""
from pathlib import Path

from django.db import migrations

BASELINE_SQL = Path(__file__).resolve().parent / 'migrations' / 'baseline_schema.sql'


class BaselineSchema(migrations.SeparateDatabaseAndState):
    def __init__(self, state_operations):
        super().__init__(state_operations=state_operations, database_operations=[])

    def deconstruct(self):
        return self.__class__.__qualname__, [], {'state_operations': self.state_operations}

    def describe(self):
        return 'Esquema de base do Money Rank (DDL do SQL Connect)'

    def database_forwards(self, app_label, schema_editor, from_state, to_state):
        if schema_editor.connection.vendor == 'postgresql':
            # Sem parâmetros: o psycopg executa o arquivo inteiro de uma vez.
            with schema_editor.connection.cursor() as cursor:
                cursor.execute(BASELINE_SQL.read_text(encoding='utf-8'))
            return
        for operation in self.state_operations:
            next_state = from_state.clone()
            operation.state_forwards(app_label, next_state)
            operation.database_forwards(app_label, schema_editor, from_state, next_state)
            from_state = next_state

    def database_backwards(self, app_label, schema_editor, from_state, to_state):
        raise migrations.exceptions.IrreversibleError('A migração de base do esquema não pode ser desfeita.')
