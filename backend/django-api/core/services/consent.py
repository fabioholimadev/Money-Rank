"""Termo de consentimento (LGPD): status, aceite e revogação."""
from django.conf import settings
from django.utils import timezone

from ..errors import ApiError
from ..models import ConsentRecord, User, UserRole


def term_version():
    return settings.MONEYRANK['CONSENT_TERM_VERSION']


def consent_required():
    return bool(settings.MONEYRANK['CONSENT_REQUIRED'])


def iso(value):
    return value.isoformat() if value else None


def record_json(row):
    if row is None:
        return None
    return {
        'id': str(row.id),
        'termVersion': row.term_version,
        'guardianName': row.guardian_name,
        'guardianRelationship': row.guardian_relationship,
        'researchUse': row.research_use,
        'acceptedAt': iso(row.accepted_at),
        'revokedAt': iso(row.revoked_at),
    }


def current_record(uid):
    return (ConsentRecord.objects.filter(user_uid=uid, term_version=term_version(), revoked_at__isnull=True)
            .order_by('-accepted_at').first())


def accepted_uids(uids):
    return set(ConsentRecord.objects.filter(user_uid__in=list(uids), term_version=term_version(),
                                            revoked_at__isnull=True).values_list('user_uid', flat=True))


def research_uids(uids):
    """Alunos com aceite vigente que autorizaram o uso dos dados na pesquisa."""
    return set(ConsentRecord.objects.filter(user_uid__in=list(uids), term_version=term_version(),
                                            revoked_at__isnull=True, research_use=True)
               .values_list('user_uid', flat=True))


def status(identity):
    user = User.objects.filter(uid=identity.uid).only('uid', 'role').first()
    applies = user is not None and user.role == UserRole.STUDENT
    record = current_record(identity.uid) if applies else None
    return {
        'required': consent_required() and applies,
        'applies': applies,
        'termVersion': term_version(),
        'accepted': record is not None,
        'record': record_json(record),
    }


def _text(value, *, min_length, max_length, error):
    text = ' '.join(str(value or '').split())
    if not min_length <= len(text) <= max_length:
        raise ApiError(error, status=400)
    return text


def accept(identity, data):
    if not isinstance(data, dict):
        raise ApiError('invalid_body', status=400)
    user = User.objects.filter(uid=identity.uid).only('uid', 'role', 'profile_completed').first()
    if user is None or not user.profile_completed:
        raise ApiError('student_profile_required', status=409)
    if user.role != UserRole.STUDENT:
        raise ApiError('consent_students_only', status=403)
    if data.get('guardianConsent') is not True or data.get('studentAssent') is not True:
        raise ApiError('consent_confirmation_required', status=400)
    if data.get('termVersion') not in (None, term_version()):
        raise ApiError('consent_term_outdated', status=409)
    guardian_name = _text(data.get('guardianName'), min_length=3, max_length=120, error='invalid_guardian_name')
    relationship = _text(data.get('guardianRelationship'), min_length=2, max_length=40,
                         error='invalid_guardian_relationship')
    existing = current_record(user.uid)
    if existing is not None:
        return record_json(existing)
    row = ConsentRecord.objects.create(
        user_uid=user.uid, term_version=term_version(), guardian_name=guardian_name,
        guardian_relationship=relationship, guardian_consent=True, student_assent=True,
        research_use=data.get('researchUse') is True,
    )
    return record_json(row)


def revoke(identity):
    now = timezone.now()
    count = ConsentRecord.objects.filter(user_uid=identity.uid, revoked_at__isnull=True).update(revoked_at=now)
    return {'revoked': count}
