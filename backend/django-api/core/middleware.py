import json
import logging
import time
import uuid

logger = logging.getLogger('moneyrank.request')


class RequestIdMiddleware:
    """Identificador por requisição e log estruturado, como na API Node."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.request_id = str(uuid.uuid4())
        started = time.monotonic()
        response = self.get_response(request)
        response['X-Request-Id'] = request.request_id
        identity = getattr(request, 'firebase_identity', None)
        logger.info(json.dumps({
            'event': 'request',
            'requestId': request.request_id,
            'method': request.method,
            'path': request.path,
            'status': response.status_code,
            'durationMs': round((time.monotonic() - started) * 1000),
            'uid': getattr(identity, 'uid', None),
        }))
        return response
