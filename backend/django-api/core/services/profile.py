"""Perfil do usuário logado (porte de getMyProfile/syncAccountAccess)."""
from django.db import transaction
from django.utils import timezone

from ..access import invalidate_access, is_admin_email, is_teacher_email
from ..models import SchoolStaffInvite, User, UserRole


def _load(uid):
    return User.objects.select_related('school').filter(uid=uid).first()


def accept_pending_staff_invite(user):
    """Aplica o convite de professor feito pelo admin ao completar o perfil."""
    if not user.profile_completed:
        return False
    with transaction.atomic():
        invite = (
            SchoolStaffInvite.objects.select_for_update()
            .filter(email__iexact=user.email, accepted_at__isnull=True)
            .first()
        )
        if invite is None:
            return False
        now = timezone.now()
        User.objects.filter(uid=user.uid).update(
            role=UserRole.TEACHER, school_id=invite.school_id, updated_at=now,
        )
        SchoolStaffInvite.objects.filter(pk=invite.pk).update(accepted_at=now)
    return True


def ensure_teacher_role(identity):
    """Promove quem está em TEACHER_EMAILS (exige perfil completo)."""
    if not is_teacher_email(identity.email):
        return 0
    return User.objects.filter(
        email__iexact=identity.normalized_email, profile_completed=True,
    ).update(role=UserRole.TEACHER, updated_at=timezone.now())


def sync_account_access(identity, user):
    if not user.profile_completed:
        return False
    changed = False
    if is_teacher_email(identity.email) and user.role != UserRole.TEACHER:
        ensure_teacher_role(identity)
        changed = True
    if is_admin_email(identity.email) and not user.is_admin:
        User.objects.filter(uid=identity.uid).update(is_admin=True, updated_at=timezone.now())
        changed = True
    if user.role != UserRole.TEACHER and accept_pending_staff_invite(user):
        changed = True
    if changed:
        invalidate_access(identity.uid)
    return changed


def get_my_profile(identity):
    user = _load(identity.uid)
    if user and sync_account_access(identity, user):
        user = _load(identity.uid)
    return user


def upsert_my_profile(identity, data):
    """Equivale a UpsertMyProfileWith{Avatar,Photo,outSyncedPhoto}."""
    now = timezone.now()
    User.objects.update_or_create(
        uid=identity.uid,
        defaults={
            'email': identity.email,
            'preferred_name': data['preferred_name'],
            'class_group': data['class_group'],
            'avatar_id': data['avatar_id'],
            'avatar_url': data['avatar_url'],
            'profile_completed': True,
            'updated_at': now,
        },
        create_defaults={
            'email': identity.email,
            'preferred_name': data['preferred_name'],
            'class_group': data['class_group'],
            'avatar_id': data['avatar_id'],
            'avatar_url': data['avatar_url'],
            'profile_completed': True,
            'created_at': now,
            'updated_at': now,
        },
    )
    ensure_teacher_role(identity)
    invalidate_access(identity.uid)
    return get_my_profile(identity)
