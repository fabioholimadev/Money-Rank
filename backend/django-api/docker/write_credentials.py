"""Grava o arquivo de credenciais da conta de serviço para o Cloud SQL Auth Proxy.

Usa as mesmas variáveis da API (FIREBASE_PROJECT_ID, FIREBASE_CLIENT_EMAIL,
FIREBASE_PRIVATE_KEY), para não duplicar o segredo no Render. O arquivo fica só
no disco temporário do contêiner, com permissão 600.
"""
import json
import os
import sys


def main(path):
    email = os.environ.get('FIREBASE_CLIENT_EMAIL', '').strip()
    key = os.environ.get('FIREBASE_PRIVATE_KEY', '').replace('\\n', '\n').strip()
    project = os.environ.get('FIREBASE_PROJECT_ID', '').strip()
    if not email or not key:
        sys.exit('FIREBASE_CLIENT_EMAIL e FIREBASE_PRIVATE_KEY são obrigatórias com CLOUD_SQL_INSTANCE.')
    credentials = {
        'type': 'service_account',
        'project_id': project,
        'private_key': key + '\n',
        'client_email': email,
        'token_uri': 'https://oauth2.googleapis.com/token',
    }
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    with os.fdopen(descriptor, 'w', encoding='utf-8') as file:
        json.dump(credentials, file)


if __name__ == '__main__':
    main(sys.argv[1])
