"""LGPD: termo de consentimento do responsável e assentimento do aluno."""
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services import consent as service


@api_view(['GET', 'POST'])
def my_consent(request):
    if request.method == 'POST':
        record = service.accept(request.user, request.data)
        return Response({**service.status(request.user), 'record': record}, status=201)
    return Response(service.status(request.user))


@api_view(['POST'])
def my_consent_revoke(request):
    return Response({**service.revoke(request.user), **service.status(request.user)})
