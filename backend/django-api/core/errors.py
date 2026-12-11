"""Erros com o mesmo formato JSON da API Node: {error, message, requestId}."""
import json
import logging

from rest_framework import exceptions, status as http_status
from rest_framework.response import Response

from .engine.js import REFUSAL_PREFIXES, EngineError

logger = logging.getLogger('moneyrank.error')

DEFAULT_MESSAGE = 'O servidor não conseguiu concluir a operação.'

# Mensagens de validação exibidas ao usuário (mesmos textos da API Node).
VALIDATION_MESSAGES = {
    'invalid_email': 'Informe um e-mail válido.',
    'invalid_school_name': 'O nome da escola deve ter pelo menos 3 caracteres.',
    'invalid_school_state': 'Use a sigla de um estado brasileiro (ex.: CE).',
    'invalid_school_id': 'Selecione uma escola válida.',
    'invalid_workshop_name': 'Informe um nome válido para a oficina.',
    'invalid_workshop_start': 'Informe quando a oficina começa.',
    'invalid_workshop_end': 'Informe quando a oficina termina.',
    'invalid_workshop_window': 'O fim da oficina precisa ser depois do início.',
    'workshop_window_in_past': 'O fim da oficina precisa estar no futuro.',
    'workshop_window_too_long': 'Uma oficina pode durar no máximo 120 dias.',
    'invalid_avatar': 'Revise os dados do perfil.',
    'invalid_avatar_url': 'Revise os dados do perfil.',
    'invalid_preferred_name': 'Revise os dados do perfil.',
    'invalid_period_id': 'Selecione um período válido.',
    'invalid_workshop_join_code': 'Informe um código de equipe com oito dígitos.',
    'invalid_workshop_team_name': 'Informe um nome válido para a equipe.',
    'invalid_workshop_full_name': 'Informe seu nome completo.',
    'invalid_workshop_class_name': 'Informe sua turma.',
    'workshop_avatar_required': 'Escolha um avatar.',
}


class ApiError(exceptions.APIException):
    """Erro com código estável. Sem `message`, a resposta traz só o código."""

    def __init__(self, code, status=400, message=None):
        super().__init__(detail=code)
        self.code = code
        self.status_code = status
        self.message = message


class ValidationFailure(ApiError):
    def __init__(self, code):
        super().__init__(code, status=400, message=VALIDATION_MESSAGES.get(code, 'Revise os dados enviados.'))


def _request_id(context):
    request = context.get('request')
    return getattr(getattr(request, '_request', request), 'request_id', None)


def exception_handler(exc, context):
    request_id = _request_id(context)
    if isinstance(exc, ApiError):
        body = {'error': exc.code, 'requestId': request_id}
        if exc.message:
            body['message'] = exc.message
        return Response(body, status=exc.status_code)
    if isinstance(exc, exceptions.NotAuthenticated):
        return Response({'error': 'missing_id_token', 'requestId': request_id}, status=401)
    if isinstance(exc, exceptions.Throttled):
        return Response({'error': 'rate_limited', 'requestId': request_id}, status=429)
    if isinstance(exc, exceptions.ParseError):
        return Response({'error': 'invalid_json', 'requestId': request_id}, status=400)
    if isinstance(exc, exceptions.MethodNotAllowed):
        return Response({'error': 'method_not_allowed', 'requestId': request_id}, status=405)
    if isinstance(exc, exceptions.APIException):
        return Response({'error': 'request_refused', 'requestId': request_id}, status=exc.status_code)
    if isinstance(exc, EngineError) and exc.message.startswith(REFUSAL_PREFIXES):
        # Mesma regra da API Node: recusa explicada ao usuário ("A atividade...",
        # "O personagem...", "Um ..."); as demais mensagens do motor viram 500.
        return Response(
            {
                'error': 'operation_refused',
                'message': exc.message,
                'diagnosticCode': request_id,
                'requestId': request_id,
            },
            status=409,
        )
    logger.exception(json.dumps({'event': 'request_error', 'requestId': request_id}))
    return Response(
        {
            'error': 'internal_error',
            'message': DEFAULT_MESSAGE,
            'diagnosticCode': request_id,
            'requestId': request_id,
        },
        status=http_status.HTTP_500_INTERNAL_SERVER_ERROR,
    )
