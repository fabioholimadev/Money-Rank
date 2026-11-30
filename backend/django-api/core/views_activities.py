"""Fase 4: atividades, trilha e extrato. Mesmos caminhos e JSON da API Node."""
from datetime import datetime, timezone as dt_timezone

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .activity_access import can_access_activity, parse_js_date
from .engine import activity as engine
from .engine import workshop as workshop_engine
from .engine.js import UNDEFINED, js_is_integer, js_number, prop, truthy
from .errors import ApiError
from .services import activities as service
from .services import periods as periods_service
from .services import workshops as workshops_service
from .validation import is_uuid
from .views import _js_parse_int


def _body(request):
    return request.data if isinstance(request.data, dict) else {}


def _phase_from(value):
    number = js_number(value)
    if not js_is_integer(number) or number < 1 or number > 4:
        return None
    return int(number)


def _runtime(uid):
    _, current = periods_service.resolve_runtime_period()
    test_grant = periods_service.active_test_run_for_user(uid)
    class_id = periods_service.pilot_class_binding(uid)
    return current, test_grant, class_id


def _session_access(uid, session, current, test_grant, class_id):
    runtime = prop(prop(session.get('answerKey'), 'runtime'), 'competitionPeriodId')
    return can_access_activity(
        user={'uid': uid, 'classId': class_id},
        current_period=current,
        test_grant=test_grant,
        session={
            'classId': class_id,
            'isTest': session['isTest'],
            'testRunId': session['testRunId'],
            'competitionPeriodId': None if runtime is UNDEFINED else runtime,
        },
        operation='SUBMIT',
    )


def _blocked(request, access, current, **extra):
    return Response(
        {
            'error': 'activity_access_blocked',
            'reason': access['reason'],
            'current': current,
            **extra,
            'requestId': getattr(request._request, 'request_id', None),
        },
        status=409,
    )


# ── Atividades regulares (fases 1 a 4) ───────────────────────────────────

@api_view(['POST'])
def start_session(request):
    uid = request.user.uid
    body = _body(request)
    current, test_grant, class_id = _runtime(uid)
    access = can_access_activity(
        user={'uid': uid, 'classId': class_id}, current_period=current, test_grant=test_grant, operation='START',
    )
    if not access['allowed']:
        return _blocked(request, access, current, testMode=bool(test_grant))
    phase = _phase_from(prop(body, 'phaseNumber'))
    if phase is None:
        raise ApiError('invalid_phase', status=400)
    activity_id = engine.ACTIVITY_IDS_BY_PHASE[phase]
    variant = prop(body, 'variantId')
    prepared = engine.build_static_session(
        phase,
        items=service.active_items(activity_id),
        random=service.secure_random,
        variant_id=variant if truthy(variant) else None,
        seen_item_ids=service.seen_item_ids(uid, activity_id),
    )
    session_id = service.new_session_id()
    is_test = access['source'] == 'TEST_RUN'
    expires_at = test_grant['endsAt'] if is_test else service.UNLIMITED_SESSION_END
    answer_key = {
        **prepared['answerKey'],
        'runtime': {
            'competitionPeriodId': access['periodId'],
            'testRunId': access['testRunId'],
            'accessSource': access['source'],
        },
    }
    common = {
        'activityId': prepared['activityId'],
        'phaseNumber': phase,
        'variantId': prepared['variantId'],
        'contentVersion': prepared['contentVersion'],
        'publicPayload': prepared['publicPayload'],
        'answerKey': answer_key,
        'expiresAt': expires_at,
    }
    if is_test:
        service.run(
            'CREATE_TEST_ACTIVITY_SESSION_AFFECTED_ROWS',
            sessionId=session_id, testRunId=access['testRunId'], actorUid=uid, **common,
        )
    else:
        service.create_session(
            session_id=session_id, uid=uid, activity_id=common['activityId'], phase_number=phase,
            variant_id=common['variantId'], content_version=common['contentVersion'],
            public_payload=common['publicPayload'], answer_key=answer_key, expires_at=expires_at,
        )
    return Response(
        {
            'sessionId': session_id,
            'phaseNumber': phase,
            'activityId': prepared['activityId'],
            'contentVersion': prepared['contentVersion'],
            'expiresAt': expires_at if is_test else None,
            'testMode': is_test,
            'testRunId': access['testRunId'],
            **prepared['publicPayload'],
        },
        status=201,
    )


@api_view(['POST'])
def step_session(request, session_id):
    uid = request.user.uid
    session = service.get_session(session_id)
    if session is None or session['userUid'] != uid or session['phaseNumber'] != 3:
        raise ApiError('session_not_found', status=404)
    current, test_grant, class_id = _runtime(uid)
    access = _session_access(uid, session, current, test_grant, class_id)
    if not access['allowed']:
        return _blocked(request, access, current)
    advanced = engine.advance_ilusao_dinheiro_session(session['answerKey'], request.data, service.secure_random)
    mission = prop(session['publicPayload'], 'mission')
    public_payload = {
        'mission': {
            **(mission if isinstance(mission, dict) else {}),
            'currentStage': 7 if advanced['completed'] else advanced['answerKey']['progress']['stage'],
            'currentCredit': advanced['currentCredit'],
            'currentItem': advanced['nextItem'],
        },
    }
    service.run(
        'UPDATE_AUTHORITATIVE_ACTIVITY_SESSION_STATE_AFFECTED_ROWS',
        sessionId=session['id'], studentUid=uid, answerKey=advanced['answerKey'], publicPayload=public_payload,
    )
    return Response({
        'completed': advanced['completed'],
        'currentCredit': advanced['currentCredit'],
        'nextItem': advanced['nextItem'],
        'answers': advanced['answerKey']['progress']['answers'],
        'idempotentReplay': advanced['idempotentReplay'],
    })


@api_view(['POST'])
def submit_session(request, session_id):
    uid = request.user.uid
    session = service.get_session(session_id)
    if session is None or session['userUid'] != uid:
        raise ApiError('session_not_found', status=404)
    prior = service.get_result(session_id)
    if prior is not None:
        return Response({**prior, 'idempotentReplay': True})
    current, test_grant, class_id = _runtime(uid)
    access = _session_access(uid, session, current, test_grant, class_id)
    if not access['allowed']:
        return _blocked(request, access, current, classId=class_id)
    answers = prop(request.data, 'answers')
    if session['phaseNumber'] == 3 and not isinstance(answers, list):
        answers = prop(prop(session['answerKey'], 'progress'), 'answers')
    result = engine.score_activity_session(session['phaseNumber'], session['answerKey'], answers)
    attempt = {
        'attemptId': session['id'],
        'sessionId': session['id'],
        'activityId': session['activityId'],
        'phaseNumber': session['phaseNumber'],
        'score': result['score'],
        'correctAnswers': result['correctAnswers'],
        'wrongAnswers': result['wrongAnswers'],
    }
    is_test = access['source'] == 'TEST_RUN'
    if is_test:
        service.run(
            'RECORD_TEST_ACTIVITY_ATTEMPT_AFFECTED_ROWS',
            testRunId=access['testRunId'], actorUid=uid, passed=result['passed'], **attempt,
        )
    else:
        service.run(
            'COMPLETE_MY_CURRENT_PHASE_AFFECTED_ROWS' if result['passed'] else 'REGISTER_MY_CURRENT_PHASE_ATTEMPT_AFFECTED_ROWS',
            studentUid=uid, **attempt,
        )
        service.run('MARK_AUTHORITATIVE_ACTIVITY_SESSION_SUBMITTED_AFFECTED_ROWS', sessionId=session['id'], studentUid=uid)
    saved = service.get_result(session['id']) or {}
    return Response({
        **saved,
        **result,
        'testMode': is_test,
        'testRunId': access['testRunId'],
        'officialRewardGranted': not is_test and (saved.get('rewardAmount') or 0) > 0,
        'idempotentReplay': False,
    })


# ── Atividades da oficina ────────────────────────────────────────────────

def is_workshop_competition_open(context, now=None):
    now = now or datetime.now(dt_timezone.utc)
    starts_at = parse_js_date((context or {}).get('startsAt'))
    ends_at = parse_js_date((context or {}).get('endsAt'))
    period_status = str((context or {}).get('periodStatus') or '').upper()
    return bool(
        context
        and context.get('eventStatus') == 'ACTIVE'
        and period_status in {'SCHEDULED', 'ACTIVE'}
        and starts_at and ends_at
        and starts_at <= now < ends_at
    )


@api_view(['POST'])
def start_workshop_session(request, activity_key):
    uid = request.user.uid
    context = workshops_service.my_context(uid)
    if context is None:
        raise ApiError('workshop_membership_required', status=403)
    if not is_workshop_competition_open(context):
        raise ApiError(
            'workshop_competition_closed', status=409,
            message='A competição ainda não está aberta. Peça ao professor para ativar o período da oficina.',
        )
    definition = workshop_engine.activity_definition(activity_key)
    prepared = workshop_engine.build_workshop_activity_session(
        activity_key,
        random=service.secure_random,
        seen_item_ids=service.seen_item_ids(uid, definition['activityId']),
    )
    session_id = service.new_session_id()
    service.create_session(
        session_id=session_id,
        uid=uid,
        activity_id=prepared['activityId'],
        phase_number=prepared['phaseNumber'],
        variant_id=activity_key,
        content_version=prepared['contentVersion'],
        public_payload=prepared['publicPayload'],
        answer_key={
            **prepared['answerKey'],
            'runtime': {
                'workshopEventId': context['eventId'],
                'competitionPeriodId': context['competitionPeriodId'],
                'teamId': context['teamId'],
            },
        },
        expires_at=context['endsAt'],
    )
    return Response(
        {
            'sessionId': session_id,
            'activityId': prepared['activityId'],
            'phaseNumber': prepared['phaseNumber'],
            'expiresAt': context['endsAt'],
            **prepared['publicPayload'],
        },
        status=201,
    )


@api_view(['POST'])
def submit_workshop_session(request, session_id):
    uid = request.user.uid
    if not is_uuid(session_id):
        raise ApiError('invalid_session_id', status=400)
    session = service.get_session(session_id)
    prior = service.get_result(session_id)
    context = workshops_service.my_context(uid)
    if session is None or session['userUid'] != uid or not session['activityId'].startswith('workshop-'):
        raise ApiError('session_not_found', status=404)
    if prior is not None:
        return Response({**prior, 'idempotentReplay': True})
    runtime_event = prop(prop(session['answerKey'], 'runtime'), 'workshopEventId')
    if context is None or runtime_event != context['eventId']:
        raise ApiError('workshop_membership_required', status=403)
    if not is_workshop_competition_open(context):
        raise ApiError(
            'workshop_competition_closed', status=409,
            message='A competição foi pausada ou encerrada antes da conclusão. Fale com o professor.',
        )
    result = workshop_engine.score_workshop_activity_session(session['answerKey'], prop(request.data, 'answers'))
    saved = service.run(
        'RECORD_WORKSHOP_ACTIVITY_ATTEMPT_AFFECTED_ROWS',
        attemptId=session['id'],
        sessionId=session['id'],
        studentUid=uid,
        activityId=session['activityId'],
        phaseNumber=session['phaseNumber'],
        score=result['score'],
        correctAnswers=result['correctAnswers'],
        wrongAnswers=result['wrongAnswers'],
    )
    if saved != 1:
        raise ApiError('workshop_attempt_refused', status=409)
    return Response({**result, 'rewardAmount': result['score'], 'officialRewardGranted': True, 'idempotentReplay': False})


# ── Aluno: progresso, extrato e trilha ───────────────────────────────────

@api_view(['GET'])
def my_progress(request):
    return Response({'progress': service.my_progress(request.user.uid)})


@api_view(['GET'])
def my_transactions(request):
    offset = max(0, _js_parse_int(request.query_params.get('offset'), 0))
    return Response({'transactions': service.my_transactions(request.user.uid, offset)})


@api_view(['POST'])
def initialize_trail(request):
    saved = service.run('INITIALIZE_MY_TRAIL_AFFECTED_ROWS', **{'auth.uid': request.user.uid})
    return Response({'saved': saved > 0})


@api_view(['POST'])
def complete_introduction(request):
    uid = request.user.uid
    saved = service.run('COMPLETE_MY_INTRODUCTION_AFFECTED_ROWS', **{'auth.uid': uid})
    return Response({'saved': saved == 1, 'transaction': service.my_transaction_by_source(uid, 'introduction-0')})


@api_view(['POST'])
def complete_content(request):
    uid = request.user.uid
    phase = _phase_from(prop(_body(request), 'phaseNumber'))
    if phase is None:
        raise ApiError('invalid_phase', status=400)
    saved = service.run('COMPLETE_MY_CURRENT_PHASE_CONTENT_AFFECTED_ROWS', phaseNumber=phase, **{'auth.uid': uid}) == 1
    transaction = service.my_transaction_by_source(uid, f'phase-{phase}-content') if saved else None
    return Response({'saved': saved, 'transaction': transaction})
