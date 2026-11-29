"""Períodos de competição (porte de periodStateFromPeriods, allowedPeriodActions,
resolveRuntimePeriod, resolveActiveTestRun e ensurePilotClass da API Node)."""
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

from django.db.models.functions import Coalesce
from django.utils import timezone as dj_timezone

from ..activity_access import parse_js_date
from ..models import (
    CompetitionPeriod,
    CompetitionPeriodScope,
    CompetitionPeriodStatus,
    TestRun,
    TestRunStatus,
    User,
    UserRole,
)
from ..serializers import iso, pg_timestamp, typed_timestamp, uuid_text

TIME_ZONE = 'America/Fortaleza'
CLASS_TO_PUBLIC = {'THIRD_DSA': '3DSA', 'THIRD_DSB': '3DSB'}


def public_class(class_group):
    return CLASS_TO_PUBLIC.get(class_group)


def local_clock(now, time_zone=TIME_ZONE):
    return now.astimezone(ZoneInfo(time_zone)).strftime('%H:%M')


def _window(period):
    starts_at = parse_js_date(period.get('startsAt'))
    ends_at = parse_js_date(period.get('endsAt'))
    if starts_at and ends_at and starts_at < ends_at:
        return starts_at, ends_at
    return None


def period_state_from_periods(periods, now=None):
    now = now or datetime.now(timezone.utc)
    candidates = []
    for period in periods if isinstance(periods, list) else []:
        window = _window(period)
        status = str(period.get('status') or '').upper()
        if window and status in {'SCHEDULED', 'ACTIVE', 'PAUSED'}:
            candidates.append({**period, 'status': status, '_starts': window[0], '_ends': window[1]})
    candidates.sort(key=lambda item: item['_starts'])
    period = next((item for item in candidates if item['_starts'] <= now < item['_ends']), None)
    next_period = next((item for item in candidates if item['_starts'] > now), None)

    if period is None:
        return {
            'state': 'BEFORE' if next_period else 'CLOSED',
            'reason': 'next_period_not_started' if next_period else 'no_open_period',
            'serverTime': iso(now),
            'timezone': TIME_ZONE,
            'classId': None,
            'hm': local_clock(now),
            'selectedPeriodId': (next_period or {}).get('id') or None,
            'selectedPeriodName': (next_period or {}).get('name') or None,
            'periodId': (next_period or {}).get('id') or None,
            'periodKey': (next_period or {}).get('periodKey') or None,
            'startsAt': iso(next_period['_starts']) if next_period else None,
            'endsAt': iso(next_period['_ends']) if next_period else None,
            'nextPeriod': {
                'id': next_period.get('id'),
                'name': next_period.get('name'),
                'startsAt': iso(next_period['_starts']),
                'endsAt': iso(next_period['_ends']),
                'status': next_period['status'],
            } if next_period else None,
        }

    period_time_zone = period.get('timeZone') or TIME_ZONE
    base = {
        'serverTime': iso(now),
        'timezone': TIME_ZONE,
        'selectedPeriodId': period.get('id'),
        'selectedPeriodName': period.get('name'),
        'periodId': period.get('id'),
        'periodKey': period.get('periodKey') or None,
        'name': period.get('name'),
        'timeZone': period_time_zone,
        'startsAt': iso(period['_starts']),
        'endsAt': iso(period['_ends']),
        'hm': local_clock(now, period_time_zone),
    }
    if period['status'] == 'PAUSED':
        return {**base, 'state': 'PAUSED', 'reason': 'period_paused_by_teacher', 'classId': None, 'nextPeriod': None}
    return {
        **base,
        'state': 'ACTIVE',
        'reason': 'scheduled_window_open' if period['status'] == 'SCHEDULED' else 'manually_active_window_open',
        'classId': None,
        'nextPeriod': None,
    }


def allowed_period_actions(period, periods, now=None):
    now = now or datetime.now(timezone.utc)
    status = str(period.get('status') or '')
    if status == 'CLOSED':
        return []
    starts_at = parse_js_date(period.get('startsAt'))
    ends_at = parse_js_date(period.get('endsAt'))
    inside_window = bool(starts_at and ends_at and starts_at <= now < ends_at)
    before_end = bool(ends_at and now < ends_at)
    another_active = any(item.get('id') != period.get('id') and item.get('status') == 'ACTIVE' for item in periods)
    actions = []
    if status in {'DRAFT', 'SCHEDULED'} and before_end:
        actions.append('SCHEDULED' if status == 'DRAFT' else 'DRAFT')
    if status in {'DRAFT', 'SCHEDULED', 'PAUSED'} and inside_window and not another_active:
        actions.append('ACTIVE')
    if status == 'ACTIVE' or (status == 'SCHEDULED' and inside_window):
        actions.append('PAUSED')
    actions.append('CLOSED')
    return list(dict.fromkeys(actions))


def list_visible_periods(now=None):
    """ListVisibleCompetitionPeriods: até 5 períodos regulares não encerrados."""
    now = now or dj_timezone.now()
    rows = (
        CompetitionPeriod.objects.filter(scope=CompetitionPeriodScope.REGULAR, ends_at__gt=now)
        .exclude(status__in=[CompetitionPeriodStatus.DRAFT, CompetitionPeriodStatus.CLOSED])
        .order_by('starts_at')[:5]
    )
    return [
        {
            'id': uuid_text(row.id),
            'name': row.name,
            'periodKey': row.period_key,
            'timeZone': row.time_zone,
            'schedule': row.schedule,
            'status': row.status,
            'startsAt': typed_timestamp(row.starts_at),
            'endsAt': typed_timestamp(row.ends_at),
            'pausedAt': typed_timestamp(row.paused_at),
            'closedAt': typed_timestamp(row.closed_at),
            'updatedAt': typed_timestamp(row.updated_at),
        }
        for row in rows
    ]


def resolve_runtime_period(now=None):
    now = now or datetime.now(timezone.utc)
    periods = list_visible_periods(now)
    return periods, period_state_from_periods(periods, now)


def _is_registered_teacher(uid):
    return User.objects.filter(uid=uid, role=UserRole.TEACHER, profile_completed=True).exists()


def list_teacher_periods(uid, limit):
    """ListTeacherCompetitionPeriods: só devolve linhas para professor no banco."""
    if not _is_registered_teacher(uid):
        return []
    rows = CompetitionPeriod.objects.filter(scope=CompetitionPeriodScope.REGULAR).order_by('-starts_at')[
        : min(max(limit, 1), 50)
    ]
    return [
        {
            'id': uuid_text(row.id),
            'name': row.name,
            'periodKey': row.period_key,
            'timeZone': row.time_zone,
            'schedule': row.schedule,
            'status': row.status,
            'startsAt': pg_timestamp(row.starts_at),
            'endsAt': pg_timestamp(row.ends_at),
            'pausedAt': pg_timestamp(row.paused_at),
            'closedAt': pg_timestamp(row.closed_at),
        }
        for row in rows
    ]


def expire_test_runs():
    """ExpireTestRuns: encerra execuções de teste vencidas."""
    now = dj_timezone.now()
    return TestRun.objects.filter(status=TestRunStatus.ACTIVE, ends_at__lte=now).update(
        status=TestRunStatus.EXPIRED,
        active_slot=None,
        ended_at=Coalesce('ended_at', 'ends_at'),
        updated_at=now,
    )


def active_test_run_for_user(uid):
    """GetActiveTestRunForUser, depois de expirar as execuções vencidas."""
    expire_test_runs()
    if not _is_registered_teacher(uid):
        return None
    now = dj_timezone.now()
    run = (
        TestRun.objects.filter(created_by_uid=uid, status=TestRunStatus.ACTIVE, starts_at__lte=now, ends_at__gt=now)
        .order_by('-created_at')
        .first()
    )
    if run is None:
        return None
    return {
        'id': uuid_text(run.id),
        'createdByUid': run.created_by_uid,
        'status': run.status,
        'durationMinutes': run.duration_minutes,
        'startsAt': pg_timestamp(run.starts_at),
        'endsAt': pg_timestamp(run.ends_at),
        'endedAt': pg_timestamp(run.ended_at),
        'cleanedAt': pg_timestamp(run.cleaned_at),
        'createdAt': pg_timestamp(run.created_at),
        'updatedAt': pg_timestamp(run.updated_at),
    }


class StudentProfileRequired(RuntimeError):
    """Sem perfil no banco. A API Node responde 500 nesse caso; mantido igual."""


def pilot_class_binding(uid):
    """ensurePilotClass: o período nunca traz turma, então só lê o vínculo."""
    user = User.objects.filter(uid=uid).values('class_group').first()
    if user is None:
        raise StudentProfileRequired('student_profile_required')
    return public_class(user['class_group'])
