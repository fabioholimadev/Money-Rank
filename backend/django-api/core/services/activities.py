"""Sessões de atividade, tentativas, trilha e extrato.

Leituras simples e a criação da sessão usam o ORM (eram consultas tipadas do
SQL Connect). Pontuação, sequência, recompensa e trilha usam o SQL do SQL
Connect sem alteração (activity_sql.py), então só rodam no PostgreSQL.
"""
import json
import secrets
import uuid

from ..activity_access import parse_js_date
from ..models import ActivityAttempt, ActivitySession, CapiCoinTransaction, PedagogicalItem, StudentProgress
from ..serializers import typed_timestamp, uuid_text
from . import activity_sql as q
from .sql import execute, select_rows

UNLIMITED_SESSION_END = '9999-12-31T23:59:59.999Z'
JSON_PARAMS = {'publicPayload', 'answerKey'}


def secure_random():
    """Mesmo sorteio da API Node: crypto.randomInt(0, 2**32) / 2**32."""
    return secrets.randbelow(2 ** 32) / 2 ** 32


def _params(name, values):
    """Monta %(pN)s a partir dos nomes das variáveis da operação."""
    names = q.PARAMS[name]
    bound = {}
    for index, variable in enumerate(names, start=1):
        value = values[variable]
        bound[f'p{index}'] = json.dumps(value, ensure_ascii=False) if variable in JSON_PARAMS else value
    return bound


def run(operation, /, **values):
    return execute(getattr(q, operation), _params(operation, values))


# ── Banco pedagógico ─────────────────────────────────────────────────────

def active_items(activity_id):
    """ListActivePedagogicalItemsForActivity (mesma ordem: dificuldade, item)."""
    rows = PedagogicalItem.objects.filter(activity_id=activity_id, active=True).order_by('difficulty', 'item_id')
    return [
        {
            'activityId': row.activity_id,
            'version': row.version,
            'itemId': row.item_id,
            'phaseNumber': row.phase_number,
            'itemType': row.item_type,
            'characterId': row.character_id,
            'difficulty': row.difficulty,
            'stage': row.stage,
            'pathCondition': row.path_condition,
            'publicPayload': row.public_payload,
            'secretPayload': row.secret_payload,
            'sourceId': row.source_id,
            'sourceUrl': row.source_url,
            'tags': list(row.tags or []),
            'active': row.active,
            'reviewStatus': row.review_status,
            'origin': row.origin,
            'contentHash': row.content_hash,
            'loadHash': row.load_id,
        }
        for row in rows
    ]


def seen_item_ids(uid, activity_id):
    rows = select_rows(
        q.LIST_STUDENT_SEEN_PEDAGOGICAL_ITEM_IDS_SEEN_ITEMS,
        _params('LIST_STUDENT_SEEN_PEDAGOGICAL_ITEM_IDS_SEEN_ITEMS', {'studentUid': uid, 'activityId': activity_id}),
    )
    return [row['itemId'] for row in rows]


# ── Sessões e tentativas ─────────────────────────────────────────────────

def new_session_id():
    return str(uuid.uuid4())


def create_session(*, session_id, uid, activity_id, phase_number, variant_id, content_version,
                   public_payload, answer_key, expires_at):
    """CreateAuthoritativeActivitySession."""
    ActivitySession.objects.create(
        id=session_id,
        user_id=uid,
        activity_id=activity_id,
        phase_number=phase_number,
        variant_id=variant_id,
        content_version=content_version,
        public_payload=public_payload,
        answer_key=answer_key,
        status='OPEN',
        expires_at=parse_js_date(expires_at),
    )


def get_session(session_id):
    """GetAuthoritativeActivitySession (contém o gabarito; uso só no servidor)."""
    row = ActivitySession.objects.filter(pk=session_id).first()
    if row is None:
        return None
    return {
        'id': uuid_text(row.id),
        'userUid': row.user_id,
        'activityId': row.activity_id,
        'phaseNumber': row.phase_number,
        'variantId': row.variant_id,
        'contentVersion': row.content_version,
        'publicPayload': row.public_payload,
        'answerKey': row.answer_key,
        'status': row.status,
        'isTest': row.is_test,
        'testRunId': uuid_text(row.test_run_id),
        'expiresAt': typed_timestamp(row.expires_at),
        'submittedAt': typed_timestamp(row.submitted_at),
        'createdAt': typed_timestamp(row.created_at),
    }


def get_result(session_id):
    """GetAuthoritativeActivityResult: a tentativa gravada para a sessão."""
    row = ActivityAttempt.objects.select_related('user').filter(activity_session_id=session_id).first()
    if row is None:
        return None
    return {
        'id': uuid_text(row.id),
        'activityId': row.activity_id,
        'phaseNumber': row.phase_number,
        'score': row.score,
        'correctAnswers': row.correct_answers,
        'wrongAnswers': row.wrong_answers,
        'passed': row.passed,
        'firstCompletion': row.first_completion,
        'rewardBase': row.reward_base,
        'streakMultiplierPercent': row.streak_multiplier_percent,
        'streakBonus': row.streak_bonus,
        'rewardAmount': row.reward_amount,
        'rewardLimitReached': row.reward_limit_reached,
        'rewardSuppressionReason': row.reward_suppression_reason,
        'isTest': row.is_test,
        'testRunId': uuid_text(row.test_run_id),
        'createdAt': typed_timestamp(row.created_at),
        'user': {'capiCoins': row.user.capi_coins, 'currentStreak': row.user.current_streak},
    }


# ── Aluno: progresso, extrato e trilha ───────────────────────────────────

def my_progress(uid):
    rows = StudentProgress.objects.filter(user_id=uid).order_by('phase_number')
    return [
        {
            'phaseNumber': row.phase_number,
            'status': row.status,
            'score': row.score,
            'attempts': row.attempts,
            'correctAnswers': row.correct_answers,
            'wrongAnswers': row.wrong_answers,
            'startedAt': typed_timestamp(row.started_at),
            'completedAt': typed_timestamp(row.completed_at),
            'updatedAt': typed_timestamp(row.updated_at),
        }
        for row in rows
    ]


def my_transactions(uid, offset):
    rows = CapiCoinTransaction.objects.filter(user_id=uid).order_by('-created_at')[offset:offset + 50]
    return [
        {
            'id': uuid_text(row.id),
            'attemptId': uuid_text(row.attempt_id),
            'amount': row.amount,
            'baseAmount': row.base_amount,
            'streakMultiplierPercent': row.streak_multiplier_percent,
            'streakBonus': row.streak_bonus,
            'transactionType': row.transaction_type,
            'reason': row.reason,
            'sourceId': row.source_id,
            'phaseNumber': row.phase_number,
            'classGroup': row.class_group,
            'competitionPeriodId': uuid_text(row.competition_period_id),
            'competitionWeek': row.competition_week.isoformat() if row.competition_week else None,
            'createdAt': typed_timestamp(row.created_at),
        }
        for row in rows
    ]


def my_transaction_by_source(uid, source_id):
    row = CapiCoinTransaction.objects.filter(user_id=uid, source_id=source_id).order_by('-created_at').first()
    if row is None:
        return None
    return {
        'id': uuid_text(row.id),
        'amount': row.amount,
        'baseAmount': row.base_amount,
        'streakMultiplierPercent': row.streak_multiplier_percent,
        'streakBonus': row.streak_bonus,
        'transactionType': row.transaction_type,
        'sourceId': row.source_id,
        'phaseNumber': row.phase_number,
        'competitionPeriodId': uuid_text(row.competition_period_id),
        'createdAt': typed_timestamp(row.created_at),
    }
