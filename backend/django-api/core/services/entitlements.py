"""Acesso aos produtos: o sistema e o jogo são vendidos separadamente.

Enquanto o modelo de negócios não estiver definido, o sistema continua aberto a
todos (SYSTEM_OPEN_BY_DEFAULT) e o jogo só aparece para quem tiver uma concessão
ativa, da escola ou da própria pessoa.
"""
from django.db.models import Q
from django.utils import timezone

from ..errors import ApiError
from ..models import Product, ProductEntitlement, School
from ..serializers import iso
from ..validation import is_uuid
from .school import _parse_datetime, _optional_text

SYSTEM_OPEN_BY_DEFAULT = True


def entitlement_json(row):
    return {
        'id': str(row.id),
        'product': row.product,
        'schoolId': str(row.school_id) if row.school_id else None,
        'userUid': row.user_uid,
        'plan': row.plan,
        'startsAt': iso(row.starts_at),
        'endsAt': iso(row.ends_at),
        'metadata': row.metadata or {},
        'createdAt': iso(row.created_at),
    }


def active_entitlements(uid, school_id, now=None):
    now = now or timezone.now()
    owner = Q(user_uid=uid)
    if school_id:
        owner |= Q(school_id=school_id)
    return ProductEntitlement.objects.filter(owner, starts_at__lte=now).filter(
        Q(ends_at__isnull=True) | Q(ends_at__gt=now),
    )


def my_access(uid, school_id):
    rows = list(active_entitlements(uid, school_id))
    products = {row.product for row in rows}
    return {
        'system': SYSTEM_OPEN_BY_DEFAULT or Product.SYSTEM in products,
        'game': Product.GAME in products,
        'entitlements': [entitlement_json(row) for row in rows],
    }


def normalize_entitlement(data):
    if not isinstance(data, dict):
        raise ApiError('invalid_body', status=400)
    product = data.get('product')
    if product not in Product.values:
        raise ApiError('invalid_product', status=400)
    school_id = data.get('schoolId') or None
    user_uid = _optional_text(data.get('userUid'), max_length=128, error='invalid_uid')
    if not school_id and not user_uid:
        raise ApiError('entitlement_owner_required', status=400)
    school = None
    if school_id:
        if not is_uuid(school_id):
            raise ApiError('invalid_school_id', status=400)
        school = School.objects.filter(pk=school_id).first()
        if school is None:
            raise ApiError('school_not_found', status=404)
    starts_at = _parse_datetime(data['startsAt'], 'invalid_entitlement_start') if data.get('startsAt') \
        else timezone.now()
    ends_at = _parse_datetime(data['endsAt'], 'invalid_entitlement_end') if data.get('endsAt') else None
    if ends_at is not None and ends_at <= starts_at:
        raise ApiError('invalid_entitlement_window', status=400)
    metadata = data.get('metadata') or {}
    if not isinstance(metadata, dict):
        raise ApiError('invalid_metadata', status=400)
    return {
        'product': product, 'school': school, 'user_uid': user_uid,
        'plan': _optional_text(data.get('plan'), max_length=40, error='invalid_plan'),
        'starts_at': starts_at, 'ends_at': ends_at, 'metadata': metadata,
    }


def list_entitlements():
    return [entitlement_json(row) for row in ProductEntitlement.objects.order_by('-created_at')[:500]]


def create_entitlement(data, creator_uid):
    return entitlement_json(ProductEntitlement.objects.create(created_by_uid=creator_uid, **data))


def end_entitlement(entitlement_id):
    if not is_uuid(entitlement_id):
        raise ApiError('invalid_entitlement_id', status=400)
    row = ProductEntitlement.objects.filter(pk=entitlement_id).first()
    if row is None:
        raise ApiError('entitlement_not_found', status=404)
    now = timezone.now()
    if row.ends_at is None or row.ends_at > now:
        row.ends_at = max(now, row.starts_at)
        row.save(update_fields=['ends_at'])
    return entitlement_json(row)
