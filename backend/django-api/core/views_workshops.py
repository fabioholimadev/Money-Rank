"""Fase 3: rotas de oficina (aluno e professor). Mesmos caminhos e JSON da API Node."""
import uuid
from datetime import datetime, timezone as dt_timezone

from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .access import IsTeacher
from .errors import ApiError
from .services import profile as profile_service
from .services import workshops as workshops_service
from .validation import (
    is_uuid,
    normalize_join_code,
    normalize_standalone_workshop_input,
    normalize_workshop_event_input,
    normalize_workshop_profile_input,
    normalize_workshop_team_input,
)
from .views import _profile_payload


def _workshop_id(value):
    if not is_uuid(value):
        raise ApiError('invalid_workshop_id', status=400)
    return value


@api_view(['GET'])
def workshop_context(request):
    return Response({'workshop': workshops_service.my_context(request.user.uid)})


@api_view(['GET'])
def workshop_team(request):
    join_code = normalize_join_code(request.query_params.get('code'))
    team = workshops_service.team_by_join_code(join_code)
    if team is None:
        raise ApiError('workshop_team_not_found', status=404)
    return Response({'team': team})


@api_view(['POST'])
def workshop_join(request):
    identity = request.user
    data = normalize_workshop_profile_input(request.data)
    email = identity.normalized_email
    if not email:
        raise ApiError('email_required', status=400)
    if workshops_service.team_by_join_code(data['join_code']) is None:
        raise ApiError('workshop_team_not_found', status=404)
    if workshops_service.join_team(identity.uid, email, data) != 1:
        raise ApiError('workshop_join_refused', status=409)
    workshops_service.assign_school_from_workshop(identity.uid)
    user = profile_service.get_my_profile(identity)
    return Response(
        {
            'profile': _profile_payload(identity, user),
            'workshop': workshops_service.my_context(identity.uid),
        },
        status=201,
    )


@api_view(['GET'])
def workshop_ranking(request):
    context = workshops_service.my_context(request.user.uid)
    if context is None:
        raise ApiError('workshop_membership_required', status=404)
    return Response({'event': context, **workshops_service.rankings(context['eventId'])})


@api_view(['GET', 'POST'])
@permission_classes([IsTeacher])
def teacher_workshops(request):
    profile_service.ensure_teacher_role(request.user)
    uid = request.user.uid
    if request.method == 'GET':
        return Response({'workshops': workshops_service.list_events(uid)})
    data = normalize_workshop_event_input(request.data)
    if workshops_service.create_event(uid, data['competition_period_id'], data['name'], data['trail_key']) != 1:
        raise ApiError('workshop_event_refused', status=409)
    return Response(
        {'workshop': workshops_service.find_event_by_period(uid, data['competition_period_id'])},
        status=201,
    )


@api_view(['POST'])
@permission_classes([IsTeacher])
def teacher_standalone_workshop(request):
    """Oficina independente: período exclusivo (escopo WORKSHOP) e oficina."""
    profile_service.ensure_teacher_role(request.user)
    uid = request.user.uid
    data = normalize_standalone_workshop_input(request.data, datetime.now(dt_timezone.utc))
    period_id = str(uuid.uuid4())
    if workshops_service.create_workshop_period(uid, period_id, data) is None:
        raise ApiError('workshop_period_refused', status=409)
    if workshops_service.create_event(uid, period_id, data['name']) != 1:
        raise ApiError('workshop_event_refused', status=409)
    return Response({'workshop': workshops_service.find_event_by_period(uid, period_id)}, status=201)


@api_view(['GET', 'POST'])
@permission_classes([IsTeacher])
def teacher_workshop_teams(request, event_id):
    profile_service.ensure_teacher_role(request.user)
    event_id = _workshop_id(event_id)
    uid = request.user.uid
    if request.method == 'GET':
        return Response({'teams': workshops_service.list_teams(uid, event_id)})
    name = normalize_workshop_team_input(request.data)['name']
    team_id = str(uuid.uuid4())
    join_code = workshops_service.create_join_code()
    if workshops_service.create_team(uid, event_id, team_id, name, join_code) != 1:
        raise ApiError('workshop_team_refused', status=409)
    return Response(
        {
            'team': {
                'id': team_id,
                'eventId': event_id,
                'name': name,
                'joinCode': join_code,
                'joinUrl': workshops_service.join_url(join_code),
                'active': True,
                'memberCount': 0,
                'capiCoins': 0,
            },
        },
        status=201,
    )


@api_view(['DELETE'])
@permission_classes([IsTeacher])
def teacher_workshop_team(request, event_id, team_id):
    profile_service.ensure_teacher_role(request.user)
    if not is_uuid(event_id) or not is_uuid(team_id):
        raise ApiError('invalid_workshop_team_id', status=400)
    if workshops_service.delete_empty_team(request.user.uid, event_id, team_id) != 1:
        raise ApiError(
            'workshop_team_delete_refused', status=409,
            message='Somente equipes vazias de uma oficina aberta podem ser apagadas.',
        )
    return Response({'deleted': True, 'teamId': team_id})


@api_view(['GET'])
@permission_classes([IsTeacher])
def teacher_workshop_ranking(request, event_id):
    profile_service.ensure_teacher_role(request.user)
    return Response(workshops_service.rankings(_workshop_id(event_id)))


@api_view(['GET'])
@permission_classes([IsTeacher])
def teacher_workshop_dashboard(request, event_id):
    profile_service.ensure_teacher_role(request.user)
    dashboard = workshops_service.teacher_dashboard(request.user.uid, _workshop_id(event_id))
    if dashboard is None:
        raise ApiError('workshop_not_found', status=404)
    return Response(dashboard)
