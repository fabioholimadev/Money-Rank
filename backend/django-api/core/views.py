"""Rotas já portadas da API Node. Os caminhos e o JSON são os mesmos."""
import os

from django.db.models import Count, Q
from rest_framework.decorators import api_view, authentication_classes, permission_classes, throttle_classes
from rest_framework.response import Response

from . import access
from .access import IsAdmin
from .errors import ApiError
from .models import PedagogicalItem
from .serializers import profile as profile_json
from .services import admin as admin_service
from .services import profile as profile_service
from .validation import (
    is_uuid,
    normalize_optional_school_id,
    normalize_profile_input,
    normalize_school_input,
    normalize_teacher_assignment,
)

EXPECTED_ACTIVE_ITEMS = 140


def _request_id(request):
    return getattr(request._request, 'request_id', None)


def _profile_payload(identity, user):
    if user is None:
        return None
    return profile_json(user, admin_override=access.is_admin_email(identity.email))


def _valid_uid(value):
    uid = str(value or '').strip()
    if not uid or len(uid) > 128:
        raise ApiError('invalid_uid', status=400)
    return uid


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
@throttle_classes([])
def healthz(request):
    return Response({'ok': True, 'service': 'money-rank-api-django', 'requestId': _request_id(request)})


@api_view(['GET'])
@authentication_classes([])
@permission_classes([])
@throttle_classes([])
def readyz(request):
    rows = (
        PedagogicalItem.objects.values('activity_id')
        .annotate(active_items=Count('item_id', filter=Q(active=True)))
        .order_by('activity_id')
    )
    counts = {row['activity_id']: row['active_items'] for row in rows}
    active_items = sum(counts.values())
    ready = active_items == EXPECTED_ACTIVE_ITEMS
    return Response(
        {
            'ok': ready,
            'service': 'money-rank-api-django',
            'database': 'postgresql',
            'activeItems': active_items,
            'counts': counts,
            'build': os.environ.get('RENDER_GIT_COMMIT') or os.environ.get('GIT_COMMIT') or 'unknown',
            'requestId': _request_id(request),
        },
        status=200 if ready else 503,
    )


@api_view(['GET', 'PUT'])
def my_profile(request):
    identity = request.user
    if request.method == 'PUT':
        user = profile_service.upsert_my_profile(identity, normalize_profile_input(request.data))
    else:
        user = profile_service.get_my_profile(identity)
    return Response({'profile': _profile_payload(identity, user)})


@api_view(['GET'])
@permission_classes([IsAdmin])
def admin_overview(request):
    return Response(admin_service.load_admin_overview())


@api_view(['POST'])
@permission_classes([IsAdmin])
def admin_create_school(request):
    created = admin_service.create_school(normalize_school_input(request.data), request.user.uid)
    if created is None:
        raise ApiError('school_name_in_use', status=409)
    return Response({'school': created}, status=201)


@api_view(['PUT'])
@permission_classes([IsAdmin])
def admin_update_school(request, school_id):
    if not is_uuid(school_id):
        raise ApiError('invalid_school_id', status=400)
    updated = admin_service.update_school(school_id, normalize_school_input(request.data, require_active=True))
    if updated is None:
        raise ApiError('school_not_found', status=404)
    return Response({'school': updated})


@api_view(['POST'])
@permission_classes([IsAdmin])
def admin_assign_teacher(request):
    data = normalize_teacher_assignment(request.data)
    result = admin_service.assign_teacher(data['email'], data['school_id'], request.user.uid)
    if result is None:
        raise ApiError('school_not_found_or_inactive', status=404)
    return Response(result, status=201)


@api_view(['DELETE'])
@permission_classes([IsAdmin])
def admin_revoke_teacher(request, uid):
    uid = _valid_uid(uid)
    if uid == request.user.uid:
        raise ApiError('cannot_revoke_self', status=400)
    if not admin_service.revoke_teacher(uid):
        raise ApiError('teacher_not_found', status=404)
    return Response({'revoked': {'uid': uid}})


@api_view(['DELETE'])
@permission_classes([IsAdmin])
def admin_delete_invite(request, invite_id):
    if not is_uuid(invite_id):
        raise ApiError('invalid_invite_id', status=400)
    if not admin_service.delete_pending_invite(invite_id):
        raise ApiError('invite_not_found', status=404)
    return Response({'deleted': True})


@api_view(['PUT'])
@permission_classes([IsAdmin])
def admin_set_user_school(request, uid):
    uid = _valid_uid(uid)
    school_id = normalize_optional_school_id((request.data or {}).get('schoolId'))
    updated = admin_service.set_user_school(uid, school_id)
    if updated is None:
        raise ApiError('user_or_school_not_found', status=404)
    return Response({'user': updated})
