"""Fase 5: ações do professor, modo de teste e diagnóstico. Mesmos caminhos e JSON da API Node."""
import os
import platform
from datetime import datetime, timezone as dt_timezone

from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response

from . import access
from . import period_validation as validation
from .access import IsTeacher
from .engine import workshop as workshop_engine
from .engine.js import prop
from .errors import ApiError
from .serializers import iso
from .services import activities as activity_service
from .services import periods as periods_service
from .services import profile as profile_service
from .services import studio as studio_service
from .services import teacher_tools as service
from .services.sql import DIAGNOSTICS
from .validation import is_uuid

PERIOD_ACTIONS = {
    'teacher-period-create': (validation.normalize_create_input, service.create_period),
    'teacher-period-delete': (validation.normalize_delete_input, service.delete_period),
    'teacher-period-update': (validation.normalize_update_input, service.update_period),
    'teacher-period-status': (validation.normalize_status_input, service.set_period_status),
}
TEACHER_ACTIONS = set(PERIOD_ACTIONS) | studio_service.TEACHER_ACTIONS


def _request_id(request):
    return getattr(request._request, 'request_id', None)


@api_view(['POST'])
def actions(request, action):
    identity = request.user
    if action in TEACHER_ACTIONS and not access.is_teacher_account(identity):
        raise ApiError('teacher_required', status=403)
    payload = request.data if request.data else {}
    if action in TEACHER_ACTIONS:
        profile_service.ensure_teacher_role(identity)
    if action in studio_service.ALL_ACTIONS:
        body, not_found = studio_service.run_action(action, payload, identity.uid)
        if not_found:
            raise ApiError(not_found, status=404)
        return Response(body)
    if action in PERIOD_ACTIONS:
        normalize, run = PERIOD_ACTIONS[action]
        return Response(run(identity.uid, normalize(payload)))
    raise ApiError('unknown_action', status=404)


# ── Modo de teste ────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsTeacher])
def test_mode(request):
    profile_service.ensure_teacher_role(request.user)
    return Response({
        'accessPolicy': service.TEST_ACCESS_POLICY,
        'testRun': service.teacher_test_run(request.user.uid),
        'serverTime': iso(datetime.now(dt_timezone.utc)),
        'timezone': periods_service.TIME_ZONE,
    })


@api_view(['POST'])
@permission_classes([IsTeacher])
def test_mode_start(request):
    profile_service.ensure_teacher_role(request.user)
    duration = validation.normalize_test_duration(prop(request.data, 'durationMinutes'))
    if service.activate_test_run(request.user.uid, duration) != 1:
        raise ApiError('test_mode_already_active', status=409)
    return Response(
        {'testRun': service.teacher_test_run(request.user.uid), 'accessPolicy': service.TEST_ACCESS_POLICY},
        status=201,
    )


@api_view(['POST'])
@permission_classes([IsTeacher])
def test_mode_end(request):
    profile_service.ensure_teacher_role(request.user)
    current = service.teacher_test_run(request.user.uid)
    if not (current or {}).get('id') or current.get('status') != 'ACTIVE':
        raise ApiError('test_mode_not_active', status=409)
    if service.end_test_run(request.user.uid, current['id']) != 1:
        raise ApiError('test_mode_end_refused', status=409)
    return Response({'testRun': service.teacher_test_run(request.user.uid)})


@api_view(['DELETE'])
@permission_classes([IsTeacher])
def test_mode_data(request):
    profile_service.ensure_teacher_role(request.user)
    current = service.teacher_test_run(request.user.uid)
    if not (current or {}).get('id') or current.get('status') not in {'ENDED', 'EXPIRED'}:
        raise ApiError('end_test_mode_before_cleanup', status=409)
    if service.clean_test_run(request.user.uid, current['id']) != 1:
        raise ApiError('test_mode_cleanup_refused', status=409)
    return Response({'testRun': service.teacher_test_run(request.user.uid), 'cleaned': True})


@api_view(['POST'])
@permission_classes([IsTeacher])
def test_mode_workshop_start(request, activity_key):
    profile_service.ensure_teacher_role(request.user)
    uid = request.user.uid
    test_run = periods_service.active_test_run_for_user(uid)
    if test_run is None:
        raise ApiError('teacher_test_mode_required', status=409)
    definition = workshop_engine.activity_definition(activity_key)
    prepared = workshop_engine.build_workshop_activity_session(
        activity_key,
        random=activity_service.secure_random,
        seen_item_ids=activity_service.seen_item_ids(uid, definition['activityId']),
    )
    session_id = activity_service.new_session_id()
    saved = activity_service.run(
        'CREATE_TEST_ACTIVITY_SESSION_AFFECTED_ROWS',
        sessionId=session_id,
        testRunId=test_run['id'],
        actorUid=uid,
        activityId=prepared['activityId'],
        phaseNumber=prepared['phaseNumber'],
        variantId=activity_key,
        contentVersion=prepared['contentVersion'],
        publicPayload=prepared['publicPayload'],
        answerKey={**prepared['answerKey'], 'runtime': {'testRunId': test_run['id'], 'accessSource': 'TEST_RUN'}},
        expiresAt=test_run['endsAt'],
    )
    if saved != 1:
        raise ApiError('teacher_test_session_refused', status=409)
    return Response(
        {
            'sessionId': session_id,
            'activityId': prepared['activityId'],
            'phaseNumber': prepared['phaseNumber'],
            'expiresAt': test_run['endsAt'],
            'testMode': True,
            **prepared['publicPayload'],
        },
        status=201,
    )


@api_view(['POST'])
@permission_classes([IsTeacher])
def test_mode_workshop_submit(request, session_id):
    profile_service.ensure_teacher_role(request.user)
    uid = request.user.uid
    if not is_uuid(session_id):
        raise ApiError('invalid_session_id', status=400)
    test_run = periods_service.active_test_run_for_user(uid)
    session = activity_service.get_session(session_id)
    prior = activity_service.get_result(session_id)
    if (session is None or session['userUid'] != uid or not session['isTest']
            or not session['activityId'].startswith('workshop-')):
        raise ApiError('session_not_found', status=404)
    if prior is not None:
        return Response({**prior, 'rewardAmount': 0, 'testMode': True, 'idempotentReplay': True})
    if test_run is None or session['testRunId'] != test_run['id']:
        raise ApiError('teacher_test_mode_required', status=409)
    result = workshop_engine.score_workshop_activity_session(session['answerKey'], prop(request.data, 'answers'))
    saved = activity_service.run(
        'RECORD_TEST_ACTIVITY_ATTEMPT_AFFECTED_ROWS',
        attemptId=session['id'],
        sessionId=session['id'],
        testRunId=test_run['id'],
        actorUid=uid,
        activityId=session['activityId'],
        phaseNumber=session['phaseNumber'],
        score=result['score'],
        correctAnswers=result['correctAnswers'],
        wrongAnswers=result['wrongAnswers'],
        passed=True,
    )
    if saved != 1:
        raise ApiError('teacher_test_attempt_refused', status=409)
    return Response({**result, 'rewardAmount': 0, 'officialRewardGranted': False, 'testMode': True, 'idempotentReplay': False})


# ── Diagnóstico ──────────────────────────────────────────────────────────

@api_view(['GET'])
@permission_classes([IsTeacher])
def diagnostics(request):
    profile_service.ensure_teacher_role(request.user)
    now = datetime.now(dt_timezone.utc)
    counts = service.bank_counts()
    _, current = periods_service.resolve_runtime_period()
    return Response({
        'serverTime': iso(now),
        'timezone': periods_service.TIME_ZONE,
        'database': {
            'accessible': True,
            'activeItems': sum(counts.values()),
            'counts': counts,
            'recognizedPeriod': current,
            'lastSuccessAt': DIAGNOSTICS['lastSuccessAt'],
            'lastFailure': DIAGNOSTICS['lastFailure'],
        },
        'render': {
            'apiCommit': os.environ.get('RENDER_GIT_COMMIT') or os.environ.get('GIT_COMMIT') or 'unknown',
            'serviceId': os.environ.get('RENDER_SERVICE_ID') or 'unknown',
            'frontendOrigin': ','.join(settings.CORS_ALLOWED_ORIGINS),
            'apiUrl': os.environ.get('RENDER_EXTERNAL_URL') or 'unknown',
            # O painel mostra "Node:"; a API Django informa o Python à parte.
            'nodeVersion': None,
            'runtime': 'django',
            'pythonVersion': platform.python_version(),
            'buildVersion': os.environ.get('MONEYRANK_BUILD_VERSION') or '1.0.0',
        },
        'requestId': _request_id(request),
    })
