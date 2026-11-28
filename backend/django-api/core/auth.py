"""Autenticação por ID token do Firebase e App Check.

Mesmo contrato da API Node: `Authorization: Bearer <idToken>` e
`X-Firebase-AppCheck`. No ambiente de teste, `x-test-uid`/`x-test-email`
substituem o token.
"""
from dataclasses import dataclass

from django.conf import settings
from rest_framework import authentication

from .errors import ApiError


@dataclass(frozen=True)
class FirebaseIdentity:
    uid: str
    email: str
    email_verified: bool

    # DRF trata o objeto como usuário autenticado.
    is_authenticated = True

    @property
    def normalized_email(self):
        return (self.email or '').strip().lower()


class FirebaseAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        config = settings.MONEYRANK
        headers = request.headers
        if config['ALLOW_TEST_IDENTITY'] and headers.get('x-test-uid'):
            identity = FirebaseIdentity(
                uid=headers['x-test-uid'],
                email=headers.get('x-test-email', 'test@example.com'),
                email_verified=True,
            )
        else:
            identity = self._verify_token(headers.get('authorization', ''))
        self._verify_app_check(headers)
        request._request.firebase_identity = identity
        return identity, None

    def authenticate_header(self, request):
        return 'Bearer'

    @staticmethod
    def _verify_token(header):
        token = header[7:].strip() if header.lower().startswith('bearer ') else ''
        if not token:
            raise ApiError('missing_id_token', status=401)
        from .firebase import verify_id_token

        try:
            claims = verify_id_token(token)
        except Exception as error:
            raise ApiError('invalid_id_token', status=401) from error
        if not claims.get('email_verified'):
            raise ApiError('email_not_verified', status=403)
        return FirebaseIdentity(uid=claims['uid'], email=claims.get('email', ''), email_verified=True)

    @staticmethod
    def _verify_app_check(headers):
        config = settings.MONEYRANK
        if not config['APP_CHECK_ENFORCED']:
            return
        if config['ALLOW_TEST_IDENTITY'] and headers.get('x-test-app-check') == 'valid':
            return
        token = headers.get('x-firebase-appcheck', '')
        if not token:
            raise ApiError('missing_app_check', status=401)
        from .firebase import verify_app_check

        try:
            verify_app_check(token)
        except Exception as error:
            raise ApiError('invalid_app_check', status=401) from error
