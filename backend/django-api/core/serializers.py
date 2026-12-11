"""Conversão para o JSON em camelCase que o frontend já consome."""
from datetime import timezone as dt_timezone


def iso(value):
    if value is None:
        return None
    if hasattr(value, 'astimezone'):
        if getattr(value, 'tzinfo', None) is None:
            value = value.replace(tzinfo=dt_timezone.utc)
        value = value.astimezone(dt_timezone.utc)
        return value.isoformat(timespec='milliseconds').replace('+00:00', 'Z')
    return value.isoformat()


def _utc(value):
    if getattr(value, 'tzinfo', None) is None:
        value = value.replace(tzinfo=dt_timezone.utc)
    return value.astimezone(dt_timezone.utc)


def pg_timestamp(value):
    """Formato do JSON do PostgreSQL (consultas `_select` do SQL Connect):
    2026-11-28T16:36:25.878+00:00, sem zeros finais na fração."""
    if value is None:
        return None
    value = _utc(value)
    text = value.strftime('%Y-%m-%dT%H:%M:%S')
    if value.microsecond:
        text += ('.%06d' % value.microsecond).rstrip('0')
    return text + '+00:00'


def typed_timestamp(value):
    """Formato das consultas tipadas do SQL Connect: 2109-01-24T01:00:00.000000Z."""
    if value is None:
        return None
    return _utc(value).strftime('%Y-%m-%dT%H:%M:%S.%fZ')


def uuid_text(value):
    return str(value) if value is not None else None


def school_summary(school):
    if school is None:
        return None
    return {'id': uuid_text(school.id), 'name': school.name, 'city': school.city, 'state': school.state}


def school_row(school):
    return {
        'id': uuid_text(school.id),
        'name': school.name,
        'city': school.city,
        'state': school.state,
        'active': school.active,
    }


def profile(user, *, admin_override=False):
    """Mesmo formato de GetMyProfile, com UUID canônico."""
    return {
        'uid': user.uid,
        'email': user.email,
        'preferredName': user.preferred_name,
        'classGroup': user.class_group,
        'role': user.role,
        'isAdmin': bool(user.is_admin) or admin_override,
        'schoolId': uuid_text(user.school_id),
        'school': school_summary(user.school),
        'avatarId': user.avatar_id,
        'avatarUrl': user.avatar_url,
        'profileCompleted': user.profile_completed,
        'capiCoins': user.capi_coins,
        'currentPhase': user.current_phase,
        'currentStreak': user.current_streak,
        'lastStreakDate': iso(user.last_streak_date),
        'createdAt': iso(user.created_at),
        'updatedAt': iso(user.updated_at),
    }
