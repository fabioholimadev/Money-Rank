"""Validações puras (porte de backend/render-api/admin.mjs e do perfil)."""
import re
from datetime import datetime, timedelta, timezone as dt_timezone
from urllib.parse import urlparse

from .errors import ValidationFailure
from .models import ProfessionalAvatar, StudentClass

UUID_PATTERN = re.compile(r'^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$', re.IGNORECASE)
EMAIL_PATTERN = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]+$')
BRAZILIAN_STATES = frozenset({
    'AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG',
    'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO',
})
MAX_WORKSHOP_WINDOW = timedelta(days=120)


def _text(value):
    return '' if value is None else str(value)


def compact_text(value, max_length):
    return ' '.join(_text(value).split())[:max_length]


def is_uuid(value):
    return bool(UUID_PATTERN.match(_text(value)))


def normalize_email(value):
    email = _text(value).strip().lower()
    if not EMAIL_PATTERN.match(email) or len(email) > 320:
        raise ValidationFailure('invalid_email')
    return email


def normalize_school_input(value, require_active=False):
    value = value if isinstance(value, dict) else {}
    name = compact_text(value.get('name'), 120)
    if len(name) < 3:
        raise ValidationFailure('invalid_school_name')
    city = compact_text(value.get('city'), 80) or None
    state = compact_text(value.get('state'), 2).upper() or None
    if state and state not in BRAZILIAN_STATES:
        raise ValidationFailure('invalid_school_state')
    result = {'name': name, 'city': city, 'state': state}
    if require_active:
        result['active'] = value.get('active') is not False
    return result


def normalize_teacher_assignment(value):
    value = value if isinstance(value, dict) else {}
    email = normalize_email(value.get('email'))
    school_id = _text(value.get('schoolId')).strip()
    if not is_uuid(school_id):
        raise ValidationFailure('invalid_school_id')
    return {'email': email, 'school_id': school_id.lower()}


def normalize_optional_school_id(value):
    if value is None or value == '':
        return None
    school_id = _text(value).strip()
    if not is_uuid(school_id):
        raise ValidationFailure('invalid_school_id')
    return school_id.lower()


def parse_instant(value):
    """Aceita ISO 8601 (com `Z` ou deslocamento). Devolve datetime em UTC ou None."""
    text = _text(value).strip()
    if not text:
        return None
    try:
        parsed = datetime.fromisoformat(text.replace('Z', '+00:00'))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=dt_timezone.utc)
    return parsed.astimezone(dt_timezone.utc)


def normalize_standalone_workshop_input(value, now):
    value = value if isinstance(value, dict) else {}
    name = compact_text(value.get('name'), 80)
    if len(name) < 3:
        raise ValidationFailure('invalid_workshop_name')
    start_now = value.get('startNow') is not False
    starts_at = now - timedelta(minutes=1) if start_now else parse_instant(value.get('startsAt'))
    ends_at = parse_instant(value.get('endsAt'))
    if starts_at is None:
        raise ValidationFailure('invalid_workshop_start')
    if ends_at is None:
        raise ValidationFailure('invalid_workshop_end')
    if ends_at <= starts_at:
        raise ValidationFailure('invalid_workshop_window')
    if ends_at <= now:
        raise ValidationFailure('workshop_window_in_past')
    if ends_at - starts_at > MAX_WORKSHOP_WINDOW:
        raise ValidationFailure('workshop_window_too_long')
    status = 'ACTIVE' if start_now or starts_at <= now else 'SCHEDULED'
    return {'name': name, 'starts_at': starts_at, 'ends_at': ends_at, 'status': status}


def normalize_profile_input(value):
    """Mesmas regras de PUT /api/me/profile na API Node."""
    value = value if isinstance(value, dict) else {}
    preferred_name = ' '.join(_text(value.get('preferredName')).split())
    if not 2 <= len(preferred_name) <= 40:
        raise ValidationFailure('invalid_preferred_name')
    class_group = _text(value.get('classGroup'))
    if class_group not in StudentClass.values:
        raise ValidationFailure('invalid_class_group')
    avatar_id = _text(value.get('avatarId')) or None
    avatar_url = _text(value.get('avatarUrl')).strip() or None
    if avatar_id:
        if avatar_id not in ProfessionalAvatar.values:
            raise ValidationFailure('invalid_avatar')
        avatar_url = None
    elif avatar_url:
        if urlparse(avatar_url).scheme != 'https':
            raise ValidationFailure('invalid_avatar_url')
    return {
        'preferred_name': preferred_name,
        'class_group': class_group,
        'avatar_id': avatar_id,
        'avatar_url': avatar_url,
    }


# ── Oficinas (porte de backend/render-api/workshop.mjs) ───────────────────

def normalize_join_code(value):
    # \d do JavaScript só aceita 0-9.
    code = re.sub(r'[^0-9]', '', _text(value))
    if not re.fullmatch(r'[0-9]{8}', code):
        raise ValidationFailure('invalid_workshop_join_code')
    return code


def normalize_workshop_event_input(value):
    value = value if isinstance(value, dict) else {}
    name = compact_text(value.get('name'), 100)
    competition_period_id = _text(value.get('competitionPeriodId')).strip()
    if len(name) < 3:
        raise ValidationFailure('invalid_workshop_name')
    if not is_uuid(competition_period_id):
        raise ValidationFailure('invalid_period_id')
    return {'name': name, 'competition_period_id': competition_period_id, 'trail_key': 'ciencia-delas'}


def normalize_workshop_team_input(value):
    value = value if isinstance(value, dict) else {}
    name = compact_text(value.get('name'), 60)
    if len(name) < 2:
        raise ValidationFailure('invalid_workshop_team_name')
    return {'name': name}


def normalize_workshop_profile_input(value):
    value = value if isinstance(value, dict) else {}
    full_name = compact_text(value.get('fullName'), 100)
    preferred_name = compact_text(value.get('preferredName'), 40)
    class_name = compact_text(value.get('className'), 80)
    join_code = normalize_join_code(value.get('joinCode'))
    avatar_id = _text(value.get('avatarId')) or None
    avatar_url = _text(value.get('avatarUrl')).strip() or None
    if len(full_name) < 3:
        raise ValidationFailure('invalid_workshop_full_name')
    if len(preferred_name) < 2:
        raise ValidationFailure('invalid_preferred_name')
    if len(class_name) < 1:
        raise ValidationFailure('invalid_workshop_class_name')
    if avatar_id and avatar_id not in ProfessionalAvatar.values:
        raise ValidationFailure('invalid_avatar')
    if not avatar_id and not avatar_url:
        raise ValidationFailure('workshop_avatar_required')
    if avatar_url and urlparse(avatar_url).scheme != 'https':
        raise ValidationFailure('invalid_avatar_url')
    return {
        'full_name': full_name,
        'preferred_name': preferred_name,
        'class_name': class_name,
        'join_code': join_code,
        'avatar_id': avatar_id,
        'avatar_url': None if avatar_id else avatar_url,
    }
