"""Configuração dos testes: SQLite em memória e identidade x-test-*."""
import os

os.environ['MONEYRANK_ENV'] = 'test'
os.environ['ADMIN_EMAILS'] = 'admin@teste.local'
os.environ['TEACHER_EMAILS'] = 'env-teacher@teste.local'
os.environ['APP_CHECK_ENFORCEMENT'] = 'false'
os.environ.pop('DATABASE_URL', None)

from .settings import *  # noqa: E402,F401,F403

DATABASES = {'default': {'ENGINE': 'django.db.backends.sqlite3', 'NAME': ':memory:'}}
REST_FRAMEWORK = {**REST_FRAMEWORK, 'DEFAULT_THROTTLE_RATES': {'uid': '10000/min'}}  # noqa: F405
