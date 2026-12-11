"""Rotas novas (dezembro/2026): turmas, ranking por escola, painel dos alunos e acesso.

Não existiam na API Node; o frontend ainda vai ganhar as telas.
"""
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from .access import IsAdmin
from .errors import ApiError
from .models import RankingSeasonStatus
from .services import entitlements as entitlement_service
from .services import school as service


# --- Escola (admin ou professor da escola) ---------------------------------

@api_view(['GET', 'POST'])
def school_classes(request, school_id):
    school = service.school_for_staff(request.user, school_id)
    if request.method == 'GET':
        include_inactive = request.query_params.get('includeInactive') == 'true'
        return Response({'classes': service.list_classes(school, include_inactive=include_inactive)})
    data = service.normalize_class_input(request.data)
    return Response({'class': service.create_class(school, data, request.user.uid)}, status=201)


@api_view(['PUT'])
def school_class(request, school_id, class_id):
    school = service.school_for_staff(request.user, school_id)
    data = service.normalize_class_input(request.data, partial=True)
    return Response({'class': service.update_class(school, class_id, data)})


@api_view(['GET', 'POST'])
def school_seasons(request, school_id):
    school = service.school_for_staff(request.user, school_id)
    if request.method == 'GET':
        current = service.current_season(school.id)
        return Response({
            'seasons': service.list_seasons(school),
            'currentSeasonId': str(current.id) if current else None,
        })
    data = service.normalize_season_input(request.data)
    activate = request.data.get('activate') is True if isinstance(request.data, dict) else False
    return Response({'season': service.create_season(school, data, request.user.uid, activate=activate)},
                    status=201)


@api_view(['PUT', 'DELETE'])
def school_season(request, school_id, season_id):
    school = service.school_for_staff(request.user, school_id)
    if request.method == 'DELETE':
        service.delete_season(school, season_id)
        return Response({'deleted': True})
    return Response({'season': service.update_season(school, season_id, request.data)})


@api_view(['POST'])
def school_season_status(request, school_id, season_id):
    school = service.school_for_staff(request.user, school_id)
    status = request.data.get('status') if isinstance(request.data, dict) else None
    return Response({'season': service.set_season_status(school, season_id, status)})


@api_view(['POST'])
def school_season_next(request, school_id, season_id):
    school = service.school_for_staff(request.user, school_id)
    return Response({'season': service.create_next_season(school, season_id, request.user.uid)}, status=201)


@api_view(['GET'])
def school_season_ranking(request, school_id, season_id):
    school = service.school_for_staff(request.user, school_id)
    season = service._get_season(school, season_id)
    return Response({
        'season': service.season_json(season),
        **service.season_ranking(season, include_uid=True, student_limit=500),
    })


@api_view(['GET'])
def school_students(request, school_id):
    school = service.school_for_staff(request.user, school_id)
    return Response(service.student_overview(school, class_id=request.query_params.get('classId') or None))


# --- Aluno -----------------------------------------------------------------

@api_view(['GET', 'PUT'])
def my_school(request):
    user = service.student_with_school(request.user)
    if request.method == 'PUT':
        class_id = request.data.get('classId') if isinstance(request.data, dict) else None
        service.join_class(user, class_id)
        user = service.student_with_school(request.user)
    classes = []
    if user.school_id:
        classes = [{'id': row['id'], 'name': row['name'], 'grade': row['grade'], 'shift': row['shift']}
                   for row in service.list_classes(user.school)]
    return Response({
        'school': {'id': str(user.school_id), 'name': user.school.name} if user.school_id else None,
        'classId': str(user.school_class_id) if user.school_class_id else None,
        'classes': classes,
    })


@api_view(['GET'])
def my_school_ranking(request):
    user = service.student_with_school(request.user)
    if user.school_id is None:
        raise ApiError('school_required', status=409)
    season = service.current_season(user.school_id)
    if season is None:
        last = user.school.ranking_seasons.filter(status=RankingSeasonStatus.CLOSED).order_by('-ends_at').first()
        return Response({
            'season': None,
            'lastSeason': service.season_json(last) if last else None,
            'classRanking': [], 'individualRanking': [], 'me': None, 'participants': 0,
        })
    return Response({
        'season': service.season_json(season),
        **service.season_ranking(season, viewer_uid=user.uid),
    })


@api_view(['GET'])
def my_access(request):
    user = service.student_with_school(request.user)
    return Response(entitlement_service.my_access(user.uid, user.school_id))


# --- Admin: acesso aos produtos --------------------------------------------

@api_view(['GET', 'POST'])
@permission_classes([IsAdmin])
def admin_entitlements(request):
    if request.method == 'GET':
        return Response({'entitlements': entitlement_service.list_entitlements()})
    data = entitlement_service.normalize_entitlement(request.data)
    return Response({'entitlement': entitlement_service.create_entitlement(data, request.user.uid)}, status=201)


@api_view(['POST'])
@permission_classes([IsAdmin])
def admin_end_entitlement(request, entitlement_id):
    return Response({'entitlement': entitlement_service.end_entitlement(entitlement_id)})


@api_view(['GET'])
def school_analytics(request, school_id):
    school = service.school_for_staff(request.user, school_id)
    try:
        days = int(request.query_params.get('days', '30'))
    except ValueError:
        raise ApiError('invalid_range', status=400) from None
    return Response(service.school_analytics(school, days=days, class_id=request.query_params.get('classId') or None))
