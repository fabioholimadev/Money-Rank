"""Porte de functions/src/activityAccess.js (usado também na fase 4)."""
from datetime import datetime, timezone

ATTRIBUTABLE_PERIOD_STATES = {'ACTIVE', 'GRACE'}


def parse_js_date(value):
    """Equivalente a Date.parse: devolve datetime UTC ou None."""
    if value is None:
        return None
    if isinstance(value, datetime):
        return value if value.tzinfo else value.replace(tzinfo=timezone.utc)
    text = str(value).strip()
    if not text:
        return None
    if text.endswith('Z'):
        text = text[:-1] + '+00:00'
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=timezone.utc)


def _valid_test_grant(test_grant, user, now):
    if not test_grant or not (user or {}).get('uid'):
        return False
    ends_at = parse_js_date(test_grant.get('endsAt'))
    return (
        test_grant.get('status') == 'ACTIVE'
        and test_grant.get('createdByUid') == user['uid']
        and ends_at is not None
        and now < ends_at
    )


def can_access_activity(*, user, current_period, test_grant, session=None, operation='START', now=None):
    now = now or datetime.now(timezone.utc)
    is_submit = operation == 'SUBMIT'
    valid_grant = _valid_test_grant(test_grant, user, now)

    # Sessões de teste continuam isoladas para nunca conceder progresso ou
    # recompensa oficial por engano.
    if session and session.get('isTest') is True:
        if valid_grant and session.get('testRunId') == test_grant['id']:
            return {
                'allowed': True, 'source': 'TEST_RUN', 'reason': 'teacher_test_grant_active',
                'periodId': None, 'testRunId': test_grant['id'],
            }
        return {
            'allowed': False, 'source': 'BLOCKED', 'reason': 'test_run_expired_or_mismatched',
            'periodId': None, 'testRunId': (test_grant or {}).get('id'),
        }

    if not is_submit and valid_grant:
        return {
            'allowed': True, 'source': 'TEST_RUN', 'reason': 'teacher_test_grant_active',
            'periodId': None, 'testRunId': test_grant['id'],
        }

    period = current_period or {}
    period_id = period.get('selectedPeriodId') if period.get('state') in ATTRIBUTABLE_PERIOD_STATES else None
    return {
        'allowed': True,
        'source': 'STANDARD_ACTIVITY',
        'reason': 'activity_submission_available' if is_submit else 'activity_available',
        'periodId': period_id or None,
        'testRunId': None,
    }


def activity_access_summary(**kwargs):
    start = can_access_activity(**kwargs, operation='START')
    submit = can_access_activity(**kwargs, operation='SUBMIT')
    return {
        'canStartActivity': start['allowed'],
        'canSubmitActivity': submit['allowed'],
        'accessSource': start['source'] if start['allowed'] else submit['source'],
        'reason': start['reason'] if start['allowed'] else submit['reason'],
    }
