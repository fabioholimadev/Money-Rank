#!/bin/sh
# Inicia a API Django. Com CLOUD_SQL_INSTANCE definida, sobe antes o Cloud SQL
# Auth Proxy em 127.0.0.1:5432, autenticado pela conta de serviço do Firebase.
set -eu

if [ -n "${CLOUD_SQL_INSTANCE:-}" ]; then
  CREDENTIALS_FILE="${TMPDIR:-/tmp}/cloud-sql-credentials.json"
  umask 077
  python docker/write_credentials.py "$CREDENTIALS_FILE"
  set -- --credentials-file "$CREDENTIALS_FILE" --address 127.0.0.1 --port 5432
  if [ "${CLOUD_SQL_IAM_AUTH:-false}" = "true" ]; then
    set -- "$@" --auto-iam-authn
    # Usuário IAM do banco = e-mail da conta de serviço sem ".gserviceaccount.com".
    if [ -z "${DATABASE_URL:-}" ]; then
      DATABASE_URL="$(python -c 'import os, urllib.parse; user = os.environ["FIREBASE_CLIENT_EMAIL"].strip().removesuffix(".gserviceaccount.com"); print("postgresql://" + urllib.parse.quote(user, safe="") + "@127.0.0.1:5432/" + os.environ.get("CLOUD_SQL_DATABASE", "money-rank-db"))')"
      export DATABASE_URL
    fi
  fi
  cloud-sql-proxy "$@" "$CLOUD_SQL_INSTANCE" &
  # Espera o proxy aceitar conexões (até 30 s).
  python - <<'PY'
import socket, sys, time
for _ in range(60):
    try:
        socket.create_connection(('127.0.0.1', 5432), timeout=1).close()
        sys.exit(0)
    except OSError:
        time.sleep(0.5)
sys.exit('cloud-sql-proxy não respondeu em 30 s')
PY
fi

# Só para um banco NOVO (vazio ou já criado por este comando): o plano grátis do
# Render não tem terminal. Não ative em um banco criado pelo SQL Connect.
if [ "${MIGRATE_ON_START:-false}" = "true" ]; then
  python manage.py migrate --noinput
  python manage.py seed_initial_data
fi

# --no-control-socket: o gunicorn 27 abre um socket de controle na pasta do
# usuário, que no contêiner (/app, do root) não pode ser criada.
exec gunicorn moneyrank.wsgi \
  --no-control-socket \
  --bind "0.0.0.0:${PORT:-8000}" \
  --workers "${WEB_CONCURRENCY:-2}" \
  --timeout 60 \
  --access-logfile -
