"""Configuração da API Django do Money Rank.

A API Django convive com a API Node (backend/render-api) durante a migração e
usa o mesmo PostgreSQL. O esquema é descrito pelas migrações do Django
(core/migrations, a partir do DDL de base do SQL Connect). Enquanto o SQL
Connect estiver em produção, não rode `migrate` no banco de produção; veja a
fase 6 em docs/MIGRACAO_DJANGO_POWER_BI.md.
"""
import os
from pathlib import Path

import dj_database_url

BASE_DIR = Path(__file__).resolve().parent.parent


def env_list(name):
    return [item.strip() for item in os.environ.get(name, '').split(',') if item.strip()]


def env_bool(name, default=False):
    value = os.environ.get(name)
    if value is None:
        return default
    return value.strip().lower() in {'1', 'true', 'yes', 'on'}


ENVIRONMENT = os.environ.get('MONEYRANK_ENV', 'development').strip().lower()
IS_PRODUCTION = ENVIRONMENT == 'production'
TESTING = ENVIRONMENT == 'test'

DEBUG = env_bool('DJANGO_DEBUG', default=not IS_PRODUCTION)
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', '')
if not SECRET_KEY:
    if IS_PRODUCTION:
        raise RuntimeError('DJANGO_SECRET_KEY é obrigatório em produção.')
    SECRET_KEY = 'dev-only-not-secret'

ALLOWED_HOSTS = env_list('DJANGO_ALLOWED_HOSTS') or (['*'] if not IS_PRODUCTION else [])
# O Render informa o endereço público do serviço.
if os.environ.get('RENDER_EXTERNAL_HOSTNAME'):
    ALLOWED_HOSTS.append(os.environ['RENDER_EXTERNAL_HOSTNAME'])

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'django.contrib.postgres',
    'corsheaders',
    'rest_framework',
    'core',
]

MIDDLEWARE = [
    'core.middleware.RequestIdMiddleware',
    'django.middleware.security.SecurityMiddleware',
    'corsheaders.middleware.CorsMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

# A API autentica por token Bearer, sem cookies de sessão: não há CSRF a
# proteger, então o middleware de CSRF não é usado.
SILENCED_SYSTEM_CHECKS = ['security.W003']
X_FRAME_OPTIONS = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF = True
if IS_PRODUCTION:
    # O Render termina o TLS no proxy e repassa X-Forwarded-Proto.
    SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')
    SECURE_SSL_REDIRECT = True
    SECURE_HSTS_SECONDS = 60 * 60 * 24 * 30
    SECURE_REDIRECT_EXEMPT = [r'^healthz$', r'^readyz$']

ROOT_URLCONF = 'moneyrank.urls'
WSGI_APPLICATION = 'moneyrank.wsgi.application'

DATABASES = {
    'default': dj_database_url.config(
        default=os.environ.get('DATABASE_URL', f'sqlite:///{BASE_DIR / "local.sqlite3"}'),
        conn_max_age=int(os.environ.get('DJANGO_CONN_MAX_AGE', '60')),
    ),
}


DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
LANGUAGE_CODE = 'pt-br'
TIME_ZONE = 'America/Fortaleza'
USE_I18N = False
USE_TZ = True

CORS_ALLOWED_ORIGINS = env_list('FRONTEND_ORIGIN')
if not IS_PRODUCTION:
    CORS_ALLOWED_ORIGIN_REGEXES = [r'^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?$']
CORS_ALLOW_HEADERS = [
    'authorization',
    'content-type',
    'x-firebase-appcheck',
    'x-request-id',
]

REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': ['core.auth.FirebaseAuthentication'],
    'DEFAULT_PERMISSION_CLASSES': ['rest_framework.permissions.IsAuthenticated'],
    'DEFAULT_RENDERER_CLASSES': ['rest_framework.renderers.JSONRenderer'],
    'DEFAULT_PARSER_CLASSES': ['rest_framework.parsers.JSONParser'],
    'EXCEPTION_HANDLER': 'core.errors.exception_handler',
    'DEFAULT_THROTTLE_CLASSES': ['core.throttling.UidRateThrottle'],
    'DEFAULT_THROTTLE_RATES': {'uid': '120/min'},
    'UNAUTHENTICATED_USER': None,
}

CACHES = {'default': {'BACKEND': 'django.core.cache.backends.locmem.LocMemCache'}}

MONEYRANK = {
    'FIREBASE_PROJECT_ID': os.environ.get('FIREBASE_PROJECT_ID', ''),
    'FIREBASE_CLIENT_EMAIL': os.environ.get('FIREBASE_CLIENT_EMAIL', ''),
    'FIREBASE_STORAGE_BUCKET': os.environ.get('FIREBASE_STORAGE_BUCKET', ''),
    'FIREBASE_PRIVATE_KEY': os.environ.get('FIREBASE_PRIVATE_KEY', '').replace('\\n', '\n'),
    'TEACHER_EMAILS': {email.lower() for email in env_list('TEACHER_EMAILS')},
    'ADMIN_EMAILS': {email.lower() for email in env_list('ADMIN_EMAILS')},
    # App Check é obrigatório em produção, como na API Node.
    'APP_CHECK_ENFORCED': IS_PRODUCTION or env_bool('APP_CHECK_ENFORCEMENT', default=True),
    # Cabeçalhos x-test-* só são aceitos no ambiente de teste.
    'ALLOW_TEST_IDENTITY': TESTING,
    'ACCESS_CACHE_SECONDS': 30,
    # LGPD: com CONSENT_REQUIRED=true, o aluno só usa a trilha depois do aceite
    # da versão atual do termo. Fica desligado até a escola validar o texto.
    'CONSENT_REQUIRED': env_bool('CONSENT_REQUIRED', default=False),
    'CONSENT_TERM_VERSION': os.environ.get('CONSENT_TERM_VERSION', '2027.1-rascunho').strip() or '2027.1-rascunho',
}

LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {'console': {'class': 'logging.StreamHandler'}},
    'root': {'handlers': ['console'], 'level': 'INFO'},
}
