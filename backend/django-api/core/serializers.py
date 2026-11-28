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
