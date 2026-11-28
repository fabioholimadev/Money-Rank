"""Papéis de professor e administrador, com cache curto.

Professor: e-mail em TEACHER_EMAILS ou `users.role = 'TEACHER'` com perfil
completo. Administrador: e-mail em ADMIN_EMAILS ou `users.is_admin`. Se o banco
falhar, o acesso é negado (falha fechada).
"""
import json
import logging

from django.conf import settings
from django.core.cache import cache
from rest_framework.permissions import BasePermission

from .errors import ApiError
from .models import User, UserRole

logger = logging.getLogger('moneyrank.access')
_MISSING = object()


def _cache_key(uid):
    return f'moneyrank:access:{uid}'


def invalidate_access(uid=None):
    if uid:
        cache.delete(_cache_key(uid))
    else:
        cache.clear()


def get_user_access(identity):
    uid = getattr(identity, 'uid', None)
    if not uid:
        return None
    cached = cache.get(_cache_key(uid), _MISSING)
    if cached is not _MISSING:
        return cached
    try:
        row = (
            User.objects.filter(uid=uid)
            .values('uid', 'email', 'role', 'is_admin', 'profile_completed', 'school_id')
            .first()
        )
    except Exception:
        logger.exception(json.dumps({'event': 'access_lookup_failed'}))
        return None
    cache.set(_cache_key(uid), row, settings.MONEYRANK['ACCESS_CACHE_SECONDS'])
    return row


def is_teacher_email(email):
    return (email or '').strip().lower() in settings.MONEYRANK['TEACHER_EMAILS']


def is_admin_email(email):
    return (email or '').strip().lower() in settings.MONEYRANK['ADMIN_EMAILS']


def is_teacher_account(identity):
    if is_teacher_email(identity.email):
        return True
    access = get_user_access(identity)
    return bool(access and access['role'] == UserRole.TEACHER and access['profile_completed'])


def is_admin_account(identity):
    if is_admin_email(identity.email):
        return True
    access = get_user_access(identity)
    return bool(access and access['is_admin'] and access['profile_completed'])


class IsTeacher(BasePermission):
    def has_permission(self, request, view):
        if not is_teacher_account(request.user):
            raise ApiError('teacher_required', status=403)
        return True


class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        if not is_admin_account(request.user):
            raise ApiError('admin_required', status=403)
        return True
