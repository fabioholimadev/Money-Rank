"""Estúdio editorial: porte de functions/src/editorialRepository.js e teacherStudio.js.

Consultas e inserções tipadas do SQL Connect usam o ORM; atualização,
revisão, publicação e arquivos usam o SQL copiado (editorial_sql.py). As
mensagens são as mesmas da API Node e seguem a mesma regra de status (409
para "O ", "A " e "Um "; 500 para as demais).
"""
import json
import re
import uuid
from pathlib import Path

from django.db import IntegrityError, transaction
from django.utils import timezone

from ..engine import editorial, studio_files
from ..engine.js import EngineError, coalesce, js_number, js_string, prop, truthy
from ..models import (
    ActivityDefinitionVersion,
    ContentAsset,
    EditorialAuditLog,
    LearningModuleVersion,
    ResearchReview,
)
from ..serializers import typed_timestamp, uuid_text
from . import editorial_sql as q
from .sql import execute, execute_returning_first, run_named

SEED = json.loads((Path(__file__).resolve().parent.parent / 'engine' / 'data' / 'editorial_seed.json').read_text(encoding='utf-8'))
TYPES = ('LEARNING_MODULE', 'ACTIVITY_DEFINITION')
RESEARCH_STATUSES = ('TEACHER_APPROVED', 'REJECTED')
PROPOSERS = ('TEACHER',)
KEY_PATTERN = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
TEACHER_ACTIONS = {
    'teacher-studio-load', 'teacher-studio-create-draft', 'teacher-studio-save-draft', 'teacher-studio-submit-review',
    'teacher-studio-publish', 'teacher-studio-create-research', 'teacher-studio-review-research',
    'teacher-studio-upload-asset',
}
PUBLIC_ACTIONS = {'published-learning-content', 'published-activity-catalog'}
ALL_ACTIONS = TEACHER_ACTIONS | PUBLIC_ACTIONS


# ── Normalizações (teacherStudio.js) ─────────────────────────────────────

def _text(value):
    return editorial.js_trim(js_string(coalesce(value, '')))


def normalize_type(value):
    entity_type = _text(value).upper()
    if entity_type not in TYPES:
        raise EngineError('Tipo editorial inválido.')
    return entity_type


def normalize_key(value):
    key = editorial.normalize_editorial_text(value, 'Identificador', 2, 96)
    if not KEY_PATTERN.match(key):
        raise EngineError('Identificador editorial inválido.')
    return key


def normalize_version_id(value):
    compact = _text(value).replace('-', '').lower()
    if not re.fullmatch(r'[0-9a-f]{32}', compact):
        raise EngineError('Versão editorial inválida.')
    return f'{compact[:8]}-{compact[8:12]}-{compact[12:16]}-{compact[16:20]}-{compact[20:]}'


def _input(value):
    return value if isinstance(value, (dict, list)) and value else {}


def normalize_draft_input(value):
    data = _input(value)
    return {
        'type': normalize_type(prop(data, 'type')),
        'versionId': normalize_version_id(prop(data, 'versionId')),
        'title': editorial.normalize_editorial_text(prop(data, 'title'), 'Título', 3, 140),
        'changeSummary': editorial.normalize_editorial_text(prop(data, 'changeSummary'), 'Resumo da mudança', 5, 240),
        'payload': prop(data, 'payload'),
    }


def normalize_research_input(value):
    data = _input(value)
    proposed_by = editorial.js_trim(js_string(coalesce(prop(data, 'proposedBy'), 'TEACHER'))).upper()
    if proposed_by not in PROPOSERS:
        raise EngineError('Origem da pesquisa inválida.')
    return {
        'activityKey': normalize_key(prop(data, 'activityKey')),
        'factKey': normalize_key(prop(data, 'factKey')),
        'title': editorial.normalize_editorial_text(prop(data, 'title'), 'Título da fonte', 3, 180),
        'claim': editorial.normalize_editorial_text(prop(data, 'claim'), 'Afirmação', 20, 1600),
        'sourceUrl': editorial.require_https_url(prop(data, 'sourceUrl'), 'URL da fonte'),
        'proposedBy': proposed_by,
    }


def normalize_research_review_input(value):
    data = _input(value)
    status = _text(prop(data, 'status')).upper()
    if status not in RESEARCH_STATUSES:
        raise EngineError('Decisão de revisão inválida.')
    notes = prop(data, 'reviewNotes')
    return {
        'reviewId': normalize_version_id(prop(data, 'reviewId')),
        'status': status,
        'reviewNotes': editorial.normalize_editorial_text(notes, 'Observação', 3, 800) if truthy(notes) else None,
    }


# ── Leituras (formato das consultas tipadas) ─────────────────────────────

def _version_json(row, key_field):
    return {
        'id': uuid_text(row.id),
        key_field: getattr(row, 'module_key' if key_field == 'moduleKey' else 'activity_key'),
        'phaseNumber': row.phase_number,
        'version': row.version,
        'status': row.status,
        'title': row.title,
        'changeSummary': row.change_summary,
        'payload': row.payload,
        'createdByUid': row.created_by_uid,
        'publishedByUid': row.published_by_uid,
        'publishedAt': typed_timestamp(row.published_at),
        'createdAt': typed_timestamp(row.created_at),
        'updatedAt': typed_timestamp(row.updated_at),
    }


def _model(entity_type):
    return (LearningModuleVersion, 'moduleKey') if entity_type == 'LEARNING_MODULE' else (ActivityDefinitionVersion, 'activityKey')


def list_studio_data():
    """ListEditorialStudioData."""
    return {
        'learningModules': [
            _version_json(row, 'moduleKey')
            for row in LearningModuleVersion.objects.order_by('module_key', '-version')[:100]
        ],
        'activities': [
            _version_json(row, 'activityKey')
            for row in ActivityDefinitionVersion.objects.order_by('activity_key', '-version')[:100]
        ],
        'research': [
            {
                'id': uuid_text(row.id), 'activityKey': row.activity_key, 'factKey': row.fact_key, 'title': row.title,
                'claim': row.claim, 'sourceUrl': row.source_url, 'proposedBy': row.proposed_by, 'status': row.status,
                'reviewNotes': row.review_notes, 'createdByUid': row.created_by_uid,
                'reviewedByUid': row.reviewed_by_uid, 'reviewedAt': typed_timestamp(row.reviewed_at),
                'createdAt': typed_timestamp(row.created_at), 'updatedAt': typed_timestamp(row.updated_at),
            }
            for row in ResearchReview.objects.order_by('status', '-created_at')[:100]
        ],
        'assets': [
            {
                'id': uuid_text(row.id), 'entityType': row.entity_type, 'entityId': uuid_text(row.entity_id),
                'assetType': row.asset_type, 'displayName': row.display_name, 'url': row.url,
                'storagePath': row.storage_path, 'mimeType': row.mime_type, 'sizeBytes': row.size_bytes,
                'sha256': row.sha256, 'createdByUid': row.created_by_uid, 'createdAt': typed_timestamp(row.created_at),
            }
            for row in ContentAsset.objects.order_by('-created_at')[:100]
        ],
        'audit': [
            {
                'id': uuid_text(row.id), 'entityType': row.entity_type, 'entityId': uuid_text(row.entity_id),
                'entityKey': row.entity_key, 'version': row.version, 'action': row.action,
                'actorUid': row.actor_uid, 'summary': row.summary, 'details': row.details,
                'createdAt': typed_timestamp(row.created_at),
            }
            for row in EditorialAuditLog.objects.order_by('-created_at')[:50]
        ],
    }


def get_version(entity_type, version_id):
    model, key_field = _model(entity_type)
    row = model.objects.filter(pk=version_id).first()
    return _version_json(row, key_field) if row else None


# ── Escritas tipadas ─────────────────────────────────────────────────────

def _create_version(entity_type, *, version_id, key, phase_number, version, status, publication_key, title,
                    change_summary, payload, actor_uid, published_by_uid, published_at):
    """Create*VersionEditorial: versão e registro de auditoria na mesma transação."""
    model, _ = _model(entity_type)
    key_column = 'module_key' if entity_type == 'LEARNING_MODULE' else 'activity_key'
    now = timezone.now()
    with transaction.atomic():
        model.objects.create(
            id=version_id, **{key_column: key}, phase_number=phase_number, version=version, status=status,
            publication_key=publication_key, title=title, change_summary=change_summary, payload=payload,
            created_by_uid=actor_uid, published_by_uid=published_by_uid, published_at=published_at,
            created_at=now, updated_at=now,
        )
        EditorialAuditLog.objects.create(
            entity_type=entity_type, entity_id=version_id, entity_key=key, version=version, action='CREATED',
            actor_uid=actor_uid, summary=change_summary, details={'initialStatus': status}, created_at=now,
        )


def ensure_editorial_seed():
    module_keys = set(LearningModuleVersion.objects.values_list('module_key', flat=True)[:100])
    activity_keys = set(ActivityDefinitionVersion.objects.values_list('activity_key', flat=True)[:100])
    jobs = [
        ('LEARNING_MODULE', item, item['moduleKey'], module_keys, editorial.validate_learning_module_payload)
        for item in SEED['learningModules']
    ] + [
        ('ACTIVITY_DEFINITION', item, item['activityKey'], activity_keys, editorial.validate_activity_definition_payload)
        for item in SEED['activityDefinitions']
    ]
    for entity_type, item, key, existing, validate in jobs:
        if key in existing:
            continue
        payload = validate(item['payload'], key, item['phaseNumber'])
        try:
            _create_version(
                entity_type, version_id=str(uuid.uuid4()), key=key, phase_number=item['phaseNumber'], version=1,
                status='PUBLISHED', publication_key=key, title=item['title'],
                change_summary='Versão estática inicial importada com segurança', payload=payload,
                actor_uid='system-seed', published_by_uid='system-seed', published_at=timezone.now(),
            )
        except IntegrityError as error:
            # Uma inicialização concorrente pode ter criado a mesma chave.
            if not re.search('unique|duplicate|already exists', str(error), re.IGNORECASE):
                raise


def _run(operation, json_params=('payload',), **values):
    return execute(*run_named(q, operation, values, json_params=json_params))


# ── Ações (editorialRepository.js) ───────────────────────────────────────

def create_draft(entity_type, key, actor_uid):
    ensure_editorial_seed()
    data = list_studio_data()
    collection = data['learningModules'] if entity_type == 'LEARNING_MODULE' else data['activities']
    key_field = 'moduleKey' if entity_type == 'LEARNING_MODULE' else 'activityKey'
    versions = sorted((item for item in collection if item[key_field] == key), key=lambda item: -item['version'])
    source = next((item for item in versions if item['status'] == 'PUBLISHED'), versions[0] if versions else None)
    if source is None:
        raise EngineError('Conteúdo editorial não encontrado.')
    existing = next((item for item in versions if item['status'] in ('DRAFT', 'IN_REVIEW')), None)
    if existing is not None:
        return existing
    version_id = str(uuid.uuid4())
    _create_version(
        entity_type, version_id=version_id, key=key, phase_number=int(source['phaseNumber']),
        version=max([item['version'] for item in versions] + [0]) + 1, status='DRAFT', publication_key=None,
        title=source['title'], change_summary='Nova versão em edição', payload=source['payload'],
        actor_uid=actor_uid, published_by_uid=None, published_at=None,
    )
    return get_version(entity_type, version_id)


def update_draft(entity_type, version_id, title, change_summary, payload, actor_uid):
    current = get_version(entity_type, version_id)
    if current is None or current['status'] != 'DRAFT':
        raise EngineError('A versão não está disponível para edição.')
    key = current['moduleKey' if entity_type == 'LEARNING_MODULE' else 'activityKey']
    validated = editorial.validate_editorial_payload(entity_type, payload, key, current['phaseNumber'])
    operation = 'UPDATE_LEARNING_MODULE_DRAFT_EDITORIAL_UPDATED_COUNT' if entity_type == 'LEARNING_MODULE' \
        else 'UPDATE_ACTIVITY_DEFINITION_DRAFT_EDITORIAL_UPDATED_COUNT'
    if _run(operation, versionId=version_id, title=title, changeSummary=change_summary, payload=validated,
            actorUid=actor_uid) != 1:
        raise EngineError('A versão foi alterada por outra sessão. Atualize o Estúdio.')
    return get_version(entity_type, version_id)


def submit_for_review(entity_type, version_id, actor_uid):
    operation = 'SUBMIT_LEARNING_MODULE_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT' if entity_type == 'LEARNING_MODULE' \
        else 'SUBMIT_ACTIVITY_DEFINITION_FOR_REVIEW_EDITORIAL_SUBMITTED_COUNT'
    if _run(operation, versionId=version_id, actorUid=actor_uid) != 1:
        raise EngineError('Somente um rascunho pode ser enviado para revisão.')
    return get_version(entity_type, version_id)


def publish(entity_type, version_id, actor_uid):
    current = get_version(entity_type, version_id)
    if current is None or current['status'] != 'IN_REVIEW':
        raise EngineError('Somente uma versão em revisão pode ser publicada.')
    key = current['moduleKey' if entity_type == 'LEARNING_MODULE' else 'activityKey']
    validated = editorial.validate_editorial_payload(entity_type, current['payload'], key, current['phaseNumber'])
    editorial.validate_pedagogical_approval(
        validated, entity_type=entity_type, key=key, approved_research_reviews=list_studio_data()['research'],
    )
    operation = 'PUBLISH_LEARNING_MODULE_VERSION_EDITORIAL_PUBLISHED_COUNT' if entity_type == 'LEARNING_MODULE' \
        else 'PUBLISH_ACTIVITY_DEFINITION_VERSION_EDITORIAL_PUBLISHED_COUNT'
    if _run(operation, versionId=version_id, actorUid=actor_uid) != 1:
        raise EngineError('A publicação foi recusada. Confirme a revisão, as aprovações e o papel de professor.')
    return get_version(entity_type, version_id)


def published_learning_module(module_key):
    ensure_editorial_seed()
    row = LearningModuleVersion.objects.filter(module_key=module_key, status='PUBLISHED').first()
    return _version_json(row, 'moduleKey') if row else None


def published_activity_definition(activity_key):
    ensure_editorial_seed()
    row = ActivityDefinitionVersion.objects.filter(activity_key=activity_key, status='PUBLISHED').first()
    return _version_json(row, 'activityKey') if row else None


def create_research(data, actor_uid):
    review_id = str(uuid.uuid4())
    now = timezone.now()
    with transaction.atomic():
        ResearchReview.objects.create(
            id=review_id, activity_key=data['activityKey'], fact_key=data['factKey'], title=data['title'],
            claim=data['claim'], source_url=data['sourceUrl'], proposed_by=data['proposedBy'],
            status='PENDING_TEACHER_REVIEW', created_by_uid=actor_uid, created_at=now, updated_at=now,
        )
        EditorialAuditLog.objects.create(
            entity_type='RESEARCH_REVIEW', entity_id=review_id, entity_key=data['factKey'], version=1,
            action='CREATED', actor_uid=actor_uid, summary='Fonte adicionada para revisão', created_at=now,
        )
    return review_id


def review_research(data, actor_uid):
    if _run('REVIEW_RESEARCH_EDITORIAL_REVIEWED_COUNT', json_params=(), reviewId=data['reviewId'],
            status=data['status'], reviewNotes=data['reviewNotes'], actorUid=actor_uid) != 1:
        raise EngineError('A pesquisa já foi revisada ou não existe.')
    return {'id': data['reviewId'], 'status': data['status']}


def create_asset_metadata(uploaded, actor_uid):
    created = execute_returning_first(*run_named(q, 'CREATE_CONTENT_ASSET_EDITORIAL_CREATED_ASSET', {
        'assetId': str(uuid.uuid4()), **{key: uploaded[key] for key in (
            'entityType', 'entityId', 'assetType', 'displayName', 'url', 'storagePath', 'mimeType', 'sizeBytes', 'sha256',
        )}, 'actorUid': actor_uid,
    }))
    if created is None:
        raise EngineError('O arquivo só pode ser associado a um rascunho por um professor autorizado.')
    return created


# ── Montagem do Estúdio (buildTeacherStudioPayload) ──────────────────────

def _public_version(item, key_field):
    return {
        'id': item['id'], 'key': item[key_field], 'phaseNumber': item['phaseNumber'], 'version': item['version'],
        'status': item['status'], 'title': item['title'], 'changeSummary': item['changeSummary'],
        'payload': item['payload'], 'publishedAt': item['publishedAt'], 'createdAt': item['createdAt'],
        'updatedAt': item['updatedAt'],
    }


def build_studio_payload(data):
    return {
        'learningModules': [_public_version(item, 'moduleKey') for item in data['learningModules']],
        'activities': [_public_version(item, 'activityKey') for item in data['activities']],
        'research': [
            {key: item[key] for key in (
                'id', 'activityKey', 'factKey', 'title', 'claim', 'sourceUrl', 'proposedBy', 'status',
                'reviewNotes', 'reviewedAt', 'createdAt', 'updatedAt',
            )}
            for item in data['research']
        ],
        'assets': [
            {
                **{key: item[key] for key in ('id', 'entityType', 'entityId', 'assetType', 'displayName', 'url', 'mimeType')},
                'sizeBytes': int(item['sizeBytes']) if item['sizeBytes'] else None,
                'sha256': item['sha256'],
                'createdAt': item['createdAt'],
            }
            for item in data['assets']
        ],
        'audit': [
            {key: item[key] for key in (
                'id', 'entityType', 'entityId', 'entityKey', 'version', 'action', 'summary', 'details', 'createdAt',
            )}
            for item in data['audit']
        ],
    }


def run_action(action, payload, actor_uid):
    """Corpo de POST /api/actions/:action para as ações editoriais."""
    if action == 'published-learning-content':
        version = published_learning_module(normalize_key(prop(payload, 'moduleKey')))
        if version is None:
            return None, 'published_content_not_found'
        return {
            'moduleKey': version['moduleKey'], 'phaseNumber': int(js_number(version['phaseNumber'])),
            'version': int(js_number(version['version'])), 'title': version['title'],
            'payload': version['payload'], 'publishedAt': version['publishedAt'],
        }, None
    if action == 'published-activity-catalog':
        version = published_activity_definition(normalize_key(prop(payload, 'activityKey')))
        if version is None:
            return None, 'published_activity_not_found'
        phase = int(js_number(version['phaseNumber']))
        return {
            'activityKey': version['activityKey'], 'phaseNumber': phase, 'version': int(js_number(version['version'])),
            'payload': None if phase == 1 else version['payload'], 'publishedAt': version['publishedAt'],
        }, None
    if action == 'teacher-studio-load':
        ensure_editorial_seed()
        return {**build_studio_payload(list_studio_data()), 'teacher': {'authorized': True}}, None
    if action == 'teacher-studio-create-draft':
        version = create_draft(normalize_type(prop(payload, 'type')), normalize_key(prop(payload, 'key')), actor_uid)
        return {'versionId': version['id'], 'version': int(version['version'])}, None
    if action == 'teacher-studio-save-draft':
        data = normalize_draft_input(payload)
        version = update_draft(data['type'], data['versionId'], data['title'], data['changeSummary'], data['payload'], actor_uid)
        return {'versionId': version['id'], 'status': version['status'], 'updatedAt': version['updatedAt']}, None
    if action == 'teacher-studio-submit-review':
        version = submit_for_review(normalize_type(prop(payload, 'type')), normalize_version_id(prop(payload, 'versionId')), actor_uid)
        return {'versionId': version['id'], 'status': version['status']}, None
    if action == 'teacher-studio-publish':
        version = publish(normalize_type(prop(payload, 'type')), normalize_version_id(prop(payload, 'versionId')), actor_uid)
        return {'versionId': version['id'], 'status': version['status'], 'publishedAt': version['publishedAt']}, None
    if action == 'teacher-studio-create-research':
        review_id = create_research(normalize_research_input(payload), actor_uid)
        return {'reviewId': review_id, 'status': 'PENDING_TEACHER_REVIEW'}, None
    if action == 'teacher-studio-review-research':
        return review_research(normalize_research_review_input(payload), actor_uid), None
    if action == 'teacher-studio-upload-asset':
        uploaded = None
        try:
            entity_type = normalize_type(prop(payload, 'type'))
            entity_id = normalize_version_id(prop(payload, 'versionId'))
            uploaded = studio_files.upload_teacher_studio_file({
                'actorUid': actor_uid, 'entityType': entity_type, 'entityId': entity_id,
                'fileName': prop(payload, 'fileName'), 'mimeType': prop(payload, 'mimeType'),
                'base64': prop(payload, 'base64'),
            })
            return {'asset': create_asset_metadata(uploaded, actor_uid)}, None
        except Exception:
            if uploaded and uploaded.get('storagePath'):
                try:
                    studio_files.delete_teacher_studio_file(uploaded['storagePath'])
                except Exception:  # noqa: BLE001 — a limpeza não pode esconder o erro original
                    pass
            raise
    raise EngineError('Ação editorial desconhecida.')
