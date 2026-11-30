"""Inicialização preguiçosa do Firebase Admin (Auth, App Check e Storage)."""
from functools import lru_cache

from django.conf import settings


@lru_cache(maxsize=1)
def firebase_app():
    import firebase_admin
    from firebase_admin import credentials

    config = settings.MONEYRANK
    options = {}
    if config['FIREBASE_PROJECT_ID']:
        options['projectId'] = config['FIREBASE_PROJECT_ID']
    if config['FIREBASE_STORAGE_BUCKET']:
        options['storageBucket'] = config['FIREBASE_STORAGE_BUCKET']
    if config['FIREBASE_CLIENT_EMAIL'] and config['FIREBASE_PRIVATE_KEY']:
        credential = credentials.Certificate({
            'type': 'service_account',
            'project_id': config['FIREBASE_PROJECT_ID'],
            'client_email': config['FIREBASE_CLIENT_EMAIL'],
            'private_key': config['FIREBASE_PRIVATE_KEY'],
            'token_uri': 'https://oauth2.googleapis.com/token',
        })
    else:
        credential = credentials.ApplicationDefault()
    return firebase_admin.initialize_app(credential, options or None)


def verify_id_token(token):
    from firebase_admin import auth

    return auth.verify_id_token(token, app=firebase_app())


def verify_app_check(token):
    from firebase_admin import app_check

    return app_check.verify_token(token, app=firebase_app())


def storage_bucket():
    from firebase_admin import storage

    return storage.bucket(app=firebase_app())
