"""Rotas já portadas da API Node. Os caminhos e o JSON são os mesmos."""
import os
import re
from datetime import datetime, timezone as dt_timezone

from django.db.models import Count, Q
from django.http import HttpResponse
from rest_framework.decorators import api_view, authentication_classes, permission_classes, throttle_classes
from rest_framework.response import Response

from . import access
from .access import IsAdmin, IsTeacher
from .activity_access import can_access_activity
from .errors import ApiError
from .models import PedagogicalItem
from .serializers import iso
from .serializers import profile as profile_json
from .services import admin as admin_service
from .services import consent as consent_service
from .services import export as export_service
from .services import periods as periods_service
from .services import profile as profile_service
from .services import reports as reports_service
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


# ── Fase 2: períodos, ranking, painel e exportação ────────────────────────

def _js_parse_int(value, default):
    """Number.parseInt(value, 10) || default, como na API Node."""
    match = re.match(r'^\s*([+-]?\d+)', str(value or ''))
    parsed = int(match.group(1)) if match else 0
    return parsed or default


@api_view(['GET'])
def current_period(request):
    uid = request.user.uid
    periods, current = periods_service.resolve_runtime_period()
    test_grant = periods_service.active_test_run_for_user(uid)
    class_id = periods_service.pilot_class_binding(uid)
    activity = can_access_activity(
        user={'uid': uid, 'classId': class_id},
        current_period=current,
        test_grant=test_grant,
        operation='START',
    )
    return Response({
        'serverTime': current['serverTime'],
        'timezone': periods_service.TIME_ZONE,
        'state': current['state'],
        'reason': activity['reason'],
        'selectedPeriodId': current['selectedPeriodId'],
        'selectedPeriodName': current['selectedPeriodName'],
        'startsAt': current['startsAt'],
        'endsAt': current['endsAt'],
        'canStartActivity': activity['allowed'],
        'canSubmitActivity': activity['allowed'],
        'nextPeriod': current['nextPeriod'],
        'testMode': {
            'active': True,
            'testRunId': test_grant['id'],
            'endsAt': test_grant['endsAt'],
            'accessPolicy': 'TEACHER_OWNER_ONLY',
        } if test_grant else {'active': False},
        'periodId': current['periodId'],
        'periodKey': current['periodKey'],
        'current': current,
        'classId': class_id,
        'periods': periods,
    })


@api_view(['GET'])
def ranking(request):
    data = reports_service.global_rankings(request.user.uid)
    class_id = str(request.query_params.get('classId') or 'TODAS').upper()
    individual = [
        row for row in data['individualRanking']
        if class_id == 'TODAS' or periods_service.public_class(row.get('classGroup')) == class_id
    ]
    return Response({
        'scope': 'ALL_TIME',
        'classId': class_id,
        'individualRanking': individual,
        'classRanking': data['classRanking'],
    })


@api_view(['GET'])
@permission_classes([IsTeacher])
def teacher_periods(request):
    profile_service.ensure_teacher_role(request.user)
    now = datetime.now(dt_timezone.utc)
    limit = min(max(_js_parse_int(request.query_params.get('limit'), 20), 1), 50)
    periods = periods_service.list_teacher_periods(request.user.uid, limit)
    recognized = periods_service.period_state_from_periods(periods, now)
    return Response({
        'serverTime': iso(now),
        'timezone': periods_service.TIME_ZONE,
        'recognizedPeriod': recognized,
        'periods': [
            {
                **period,
                'allowedActions': periods_service.allowed_period_actions(period, periods, now),
                'recognizedByApi': period['id'] == recognized['selectedPeriodId'],
            }
            for period in periods
        ],
    })


@api_view(['GET'])
@permission_classes([IsTeacher])
def teacher_dashboard(request):
    profile_service.ensure_teacher_role(request.user)
    period_id = str(request.query_params.get('periodId') or '').strip()
    if not is_uuid(period_id):
        raise ApiError('invalid_period_id', status=400)
    return Response(reports_service.teacher_dashboard(request.user.uid, period_id))


def _export_period_id(requested):
    if requested:
        if not is_uuid(requested):
            raise ApiError('invalid_period_id', status=400, message='Selecione um período válido.')
        return requested
    _, current = periods_service.resolve_runtime_period()
    if current['state'] != 'ACTIVE' or not current['selectedPeriodId']:
        raise ApiError(
            'no_official_period_for_export', status=409,
            message='Não existe período oficial ativo para exportação.',
        )
    return current['selectedPeriodId']


@api_view(['GET'])
@permission_classes([IsTeacher])
def teacher_export(request):
    profile_service.ensure_teacher_role(request.user)
    period_id = _export_period_id(str(request.query_params.get('periodId') or ''))
    class_id = str(request.query_params.get('classId') or 'TODAS').upper()
    if class_id not in export_service.CLASS_FILTERS:
        raise ApiError('invalid_class_filter', status=400)
    dashboard = reports_service.teacher_dashboard(request.user.uid, period_id)
    export_rows = reports_service.pilot_export_rows(period_id)
    student_uids = [row.get('studentUid') for row in dashboard.get('studentMetrics') or [] if row.get('studentUid')]
    consented = consent_service.research_uids(student_uids)
    content = export_service.build_workbook(
        export_service.build_sheets(period_id, class_id, dashboard, export_rows, consented_uids=consented),
    )
    response = HttpResponse(
        content, content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
    )
    response['Content-Disposition'] = f'attachment; filename="money-rank-{class_id.lower()}.xlsx"'
    return response
