"""Modelos Django das tabelas do Money Rank.

Espelham `dataconnect/schema/schema.gql` coluna a coluna. A migração
0001_baseline recria exatamente o esquema feito pelo SQL Connect (DDL em
core/migrations/baseline_schema.sql). Em bancos que já existem, ela é marcada
como aplicada (`migrate core 0001 --fake`) na troca de dono do esquema; veja a
fase 6 em docs/MIGRACAO_DJANGO_POWER_BI.md.
"""
import re
import uuid

from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.utils import timezone

MANAGED = True


class UserRole(models.TextChoices):
    STUDENT = 'STUDENT'
    TEACHER = 'TEACHER'


class StudentClass(models.TextChoices):
    THIRD_DSA = 'THIRD_DSA'
    THIRD_DSB = 'THIRD_DSB'


class ProfessionalAvatar(models.TextChoices):
    CAPI_CIENTISTA = 'CAPI_CIENTISTA'
    CAPI_PROFESSORA = 'CAPI_PROFESSORA'
    CAPI_PROGRAMADORA = 'CAPI_PROGRAMADORA'
    CAPI_ECONOMISTA = 'CAPI_ECONOMISTA'
    CAPI_MEDICA = 'CAPI_MEDICA'
    CAPI_ENGENHEIRA = 'CAPI_ENGENHEIRA'


class ProgressStatus(models.TextChoices):
    NOT_STARTED = 'NOT_STARTED'
    IN_PROGRESS = 'IN_PROGRESS'
    COMPLETED = 'COMPLETED'


class CapiCoinTransactionType(models.TextChoices):
    CONTENT_REWARD = 'CONTENT_REWARD'
    ACTIVITY_REWARD = 'ACTIVITY_REWARD'
    STREAK_BONUS = 'STREAK_BONUS'
    PURCHASE = 'PURCHASE'
    ADMIN_ADJUSTMENT = 'ADMIN_ADJUSTMENT'
    ACTIVITY_REPEAT_REWARD = 'ACTIVITY_REPEAT_REWARD'
    PERIOD_CLOSE_ADJUSTMENT = 'PERIOD_CLOSE_ADJUSTMENT'


class RewardSuppressionReason(models.TextChoices):
    NONE = 'NONE'
    RATE_LIMIT = 'RATE_LIMIT'
    DAILY_LIMIT = 'DAILY_LIMIT'


class CompetitionPeriodStatus(models.TextChoices):
    DRAFT = 'DRAFT'
    SCHEDULED = 'SCHEDULED'
    ACTIVE = 'ACTIVE'
    PAUSED = 'PAUSED'
    CLOSED = 'CLOSED'


class CompetitionPeriodScope(models.TextChoices):
    REGULAR = 'REGULAR'
    WORKSHOP = 'WORKSHOP'


class ActivitySessionStatus(models.TextChoices):
    OPEN = 'OPEN'
    SUBMITTED = 'SUBMITTED'
    EXPIRED = 'EXPIRED'


class TestRunStatus(models.TextChoices):
    ACTIVE = 'ACTIVE'
    ENDED = 'ENDED'
    EXPIRED = 'EXPIRED'
    CLEANED = 'CLEANED'


class TestRunAuditAction(models.TextChoices):
    ACTIVATED = 'ACTIVATED'
    SESSION_STARTED = 'SESSION_STARTED'
    SUBMITTED = 'SUBMITTED'
    ENDED = 'ENDED'
    CLEANED = 'CLEANED'


class WorkshopStatus(models.TextChoices):
    DRAFT = 'DRAFT'
    ACTIVE = 'ACTIVE'
    CLOSED = 'CLOSED'


class EditorialStatus(models.TextChoices):
    DRAFT = 'DRAFT'
    IN_REVIEW = 'IN_REVIEW'
    PUBLISHED = 'PUBLISHED'
    ARCHIVED = 'ARCHIVED'


class EditorialEntityType(models.TextChoices):
    LEARNING_MODULE = 'LEARNING_MODULE'
    ACTIVITY_DEFINITION = 'ACTIVITY_DEFINITION'
    RESEARCH_REVIEW = 'RESEARCH_REVIEW'


class ResearchReviewStatus(models.TextChoices):
    PENDING_TEACHER_REVIEW = 'PENDING_TEACHER_REVIEW'
    TEACHER_APPROVED = 'TEACHER_APPROVED'
    REJECTED = 'REJECTED'


class ContentAssetType(models.TextChoices):
    VIDEO = 'VIDEO'
    SLIDES = 'SLIDES'
    DOCUMENT = 'DOCUMENT'
    SUMMARY = 'SUMMARY'
    EXTERNAL_LINK = 'EXTERNAL_LINK'


class PedagogicalItemType(models.TextChoices):
    QUESTION = 'QUESTION'
    DECISION = 'DECISION'
    PATH = 'PATH'
    CARD = 'CARD'


class PedagogicalDifficulty(models.TextChoices):
    EASY = 'EASY'
    MEDIUM = 'MEDIUM'
    HARD = 'HARD'


class PedagogicalReviewStatus(models.TextChoices):
    PILOT_UNREVIEWED = 'PILOT_UNREVIEWED'
    TECHNICALLY_APPROVED = 'TECHNICALLY_APPROVED'
    PEDAGOGICALLY_APPROVED = 'PEDAGOGICALLY_APPROVED'
    FULLY_APPROVED = 'FULLY_APPROVED'


class PgEnumField(models.CharField):
    """Coluna de um enum do PostgreSQL (CREATE TYPE ... AS ENUM).

    No PostgreSQL o tipo da coluna é o enum; em outros bancos (SQLite dos
    testes), texto. Os valores são lidos e gravados como texto.
    """

    def __init__(self, *args, enum_type, **kwargs):
        self.enum_type = enum_type
        super().__init__(*args, **kwargs)

    def db_type(self, connection):
        if connection.vendor == 'postgresql':
            return self.enum_type
        return super().db_type(connection)

    def deconstruct(self):
        name, path, args, kwargs = super().deconstruct()
        kwargs['enum_type'] = self.enum_type
        return name, path, args, kwargs


class FixedCharField(models.CharField):
    """character(n) do PostgreSQL (o código de equipe é sempre de 8 dígitos)."""

    def db_type(self, connection):
        if connection.vendor == 'postgresql':
            return f'character({self.max_length})'
        return super().db_type(connection)


def enum_type_name(choices):
    """StudentClass → student_class (mesmo nome do tipo criado pelo SQL Connect)."""
    return re.sub(r'(?<!^)(?=[A-Z])', '_', choices.__name__).lower()


def enum_field(choices, *, default=None, null=False, db_column=None, db_index=False):
    return PgEnumField(
        max_length=32,
        enum_type=enum_type_name(choices),
        choices=choices.choices,
        default=default,
        null=null,
        blank=null,
        db_column=db_column,
        db_index=db_index,
    )


def uuid_pk():
    return models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)


def created_at():
    return models.DateTimeField(db_column='created_at', default=timezone.now)


def updated_at():
    return models.DateTimeField(db_column='updated_at', default=timezone.now)


def user_fk(column='user_uid', related_name='+'):
    return models.ForeignKey(
        'User',
        db_column=column,
        to_field='uid',
        on_delete=models.DO_NOTHING,
        related_name=related_name,
        db_constraint=False,
    )


class School(models.Model):
    id = uuid_pk()
    name = models.CharField(max_length=120, unique=True)
    city = models.CharField(max_length=80, null=True, blank=True)
    state = models.CharField(max_length=2, null=True, blank=True)
    active = models.BooleanField(default=True, db_index=True)
    created_by_uid = models.CharField(max_length=128, null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'schools'


class SchoolStaffInvite(models.Model):
    id = uuid_pk()
    email = models.CharField(max_length=320, unique=True)
    school = models.ForeignKey(School, db_column='school_id', on_delete=models.DO_NOTHING, related_name='invites')
    invited_by_uid = models.CharField(max_length=128)
    accepted_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'school_staff_invites'


class User(models.Model):
    uid = models.CharField(max_length=128, primary_key=True, db_column='firebase_uid')
    email = models.CharField(max_length=320, unique=True)
    preferred_name = models.CharField(max_length=40)
    class_group = enum_field(StudentClass, null=True, db_index=True)
    role = enum_field(UserRole, default=UserRole.STUDENT, db_index=True)
    is_admin = models.BooleanField(default=False)
    school = models.ForeignKey(
        School,
        db_column='school_id',
        null=True,
        blank=True,
        on_delete=models.DO_NOTHING,
        related_name='members',
    )
    # Turma cadastrada pela escola (substitui aos poucos o enum fixo class_group).
    school_class = models.ForeignKey(
        'SchoolClass',
        db_column='school_class_id',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='students',
    )
    avatar_id = enum_field(ProfessionalAvatar, null=True)
    avatar_url = models.CharField(max_length=2048, null=True, blank=True)
    profile_completed = models.BooleanField(default=False)
    is_test = models.BooleanField(default=False)
    test_run_id = models.CharField(max_length=96, null=True, blank=True, db_index=True)
    origin = models.CharField(max_length=32, null=True, blank=True)
    capi_coins = models.IntegerField(default=0)
    current_phase = models.IntegerField(default=0)
    current_streak = models.IntegerField(default=0)
    last_streak_date = models.DateField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'users'


class StudentProgress(models.Model):
    pk = models.CompositePrimaryKey('user', 'phase_number')
    user = user_fk()
    phase_number = models.IntegerField()
    status = enum_field(ProgressStatus, default=ProgressStatus.NOT_STARTED, db_index=True)
    score = models.IntegerField(default=0)
    attempts = models.IntegerField(default=0)
    correct_answers = models.IntegerField(default=0)
    wrong_answers = models.IntegerField(default=0)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'student_progress'


class ActivitySession(models.Model):
    id = uuid_pk()
    user = user_fk()
    activity_id = models.CharField(max_length=128)
    phase_number = models.IntegerField()
    variant_id = models.CharField(max_length=128, null=True, blank=True)
    content_version = models.CharField(max_length=32)
    public_payload = models.JSONField()
    answer_key = models.JSONField()
    status = enum_field(ActivitySessionStatus, default=ActivitySessionStatus.OPEN, db_index=True)
    is_test = models.BooleanField(default=False, db_index=True)
    test_run_id = models.UUIDField(null=True, blank=True, db_index=True)
    expires_at = models.DateTimeField(db_index=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'activity_sessions'


class ActivityAttempt(models.Model):
    id = uuid_pk()
    user = user_fk()
    activity_id = models.CharField(max_length=128)
    activity_session = models.OneToOneField(
        ActivitySession,
        db_column='activity_session_id',
        null=True,
        blank=True,
        on_delete=models.DO_NOTHING,
        related_name='attempt',
    )
    phase_number = models.IntegerField()
    score = models.IntegerField()
    correct_answers = models.IntegerField()
    wrong_answers = models.IntegerField()
    passed = models.BooleanField()
    first_completion = models.BooleanField()
    reward_base = models.IntegerField(default=0)
    streak_multiplier_percent = models.IntegerField(default=100)
    streak_bonus = models.IntegerField(default=0)
    reward_amount = models.IntegerField(default=0)
    reward_limit_reached = models.BooleanField(default=False)
    reward_suppression_reason = enum_field(RewardSuppressionReason, default=RewardSuppressionReason.NONE)
    is_test = models.BooleanField(default=False, db_index=True)
    test_run_id = models.UUIDField(null=True, blank=True, db_index=True)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'activity_attempts'


class LearningModuleVersion(models.Model):
    id = uuid_pk()
    module_key = models.CharField(max_length=64)
    phase_number = models.IntegerField()
    version = models.IntegerField()
    status = enum_field(EditorialStatus, default=EditorialStatus.DRAFT)
    publication_key = models.CharField(max_length=64, null=True, blank=True, unique=True)
    title = models.CharField(max_length=140)
    change_summary = models.CharField(max_length=240)
    payload = models.JSONField()
    created_by_uid = models.CharField(max_length=128)
    published_by_uid = models.CharField(max_length=128, null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'learning_module_versions'
        unique_together = [('module_key', 'version')]


class ActivityDefinitionVersion(models.Model):
    id = uuid_pk()
    activity_key = models.CharField(max_length=96)
    phase_number = models.IntegerField()
    version = models.IntegerField()
    status = enum_field(EditorialStatus, default=EditorialStatus.DRAFT)
    publication_key = models.CharField(max_length=96, null=True, blank=True, unique=True)
    title = models.CharField(max_length=140)
    change_summary = models.CharField(max_length=240)
    payload = models.JSONField()
    created_by_uid = models.CharField(max_length=128)
    published_by_uid = models.CharField(max_length=128, null=True, blank=True)
    published_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'activity_definition_versions'
        unique_together = [('activity_key', 'version')]


class ContentAsset(models.Model):
    id = uuid_pk()
    entity_type = enum_field(EditorialEntityType)
    entity_id = models.UUIDField()
    asset_type = enum_field(ContentAssetType)
    display_name = models.CharField(max_length=160)
    url = models.CharField(max_length=2048)
    storage_path = models.CharField(max_length=512, null=True, blank=True)
    mime_type = models.CharField(max_length=120, null=True, blank=True)
    size_bytes = models.BigIntegerField(null=True, blank=True)
    sha256 = models.CharField(max_length=64, null=True, blank=True)
    created_by_uid = models.CharField(max_length=128)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'content_assets'


class ResearchReview(models.Model):
    id = uuid_pk()
    activity_key = models.CharField(max_length=96)
    fact_key = models.CharField(max_length=96)
    title = models.CharField(max_length=180)
    claim = models.TextField()
    source_url = models.CharField(max_length=2048)
    proposed_by = models.CharField(max_length=32)
    status = enum_field(ResearchReviewStatus, default=ResearchReviewStatus.PENDING_TEACHER_REVIEW)
    review_notes = models.TextField(null=True, blank=True)
    created_by_uid = models.CharField(max_length=128)
    reviewed_by_uid = models.CharField(max_length=128, null=True, blank=True)
    reviewed_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'research_reviews'


class EditorialAuditLog(models.Model):
    id = uuid_pk()
    entity_type = enum_field(EditorialEntityType)
    entity_id = models.UUIDField()
    entity_key = models.CharField(max_length=96)
    version = models.IntegerField()
    action = models.CharField(max_length=32)
    actor_uid = models.CharField(max_length=128)
    summary = models.CharField(max_length=240)
    details = models.JSONField(null=True, blank=True)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'editorial_audit_log'


class EconomyConfig(models.Model):
    config_key = models.CharField(max_length=32, primary_key=True)
    first_content_reward = models.IntegerField(default=20)
    first_activity_reward = models.IntegerField(default=100)
    repeat_activity_reward = models.IntegerField(default=20)
    rewarded_repeat_limit_per_day = models.IntegerField(null=True, blank=True)
    minimum_rewarded_attempt_interval_seconds = models.IntegerField(default=30)
    streak_tier_3_percent = models.IntegerField(default=110)
    streak_tier_5_percent = models.IntegerField(default=120)
    streak_tier_7_percent = models.IntegerField(default=130)
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'economy_config'


class CompetitionPeriod(models.Model):
    id = uuid_pk()
    name = models.CharField(max_length=80)
    period_key = models.CharField(max_length=96, null=True, blank=True, unique=True)
    time_zone = models.CharField(max_length=64, default='America/Fortaleza')
    schedule = models.JSONField(null=True, blank=True)
    scope = enum_field(CompetitionPeriodScope, default=CompetitionPeriodScope.REGULAR, db_index=True)
    status = enum_field(CompetitionPeriodStatus, default=CompetitionPeriodStatus.DRAFT)
    active_slot = models.CharField(max_length=16, null=True, blank=True, unique=True)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    paused_at = models.DateTimeField(null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'competition_periods'


class WorkshopEvent(models.Model):
    id = uuid_pk()
    name = models.CharField(max_length=100)
    trail_key = models.CharField(max_length=64, default='ciencia-delas')
    status = enum_field(WorkshopStatus, default=WorkshopStatus.DRAFT, db_index=True)
    competition_period = models.OneToOneField(
        CompetitionPeriod,
        db_column='competition_period_id',
        on_delete=models.DO_NOTHING,
        related_name='workshop',
    )
    school = models.ForeignKey(
        School,
        db_column='school_id',
        null=True,
        blank=True,
        on_delete=models.DO_NOTHING,
        related_name='workshops',
    )
    created_by = user_fk('created_by_uid', related_name='created_workshops')
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'workshop_events'


class WorkshopTeam(models.Model):
    id = uuid_pk()
    event = models.ForeignKey(WorkshopEvent, db_column='event_id', on_delete=models.DO_NOTHING, related_name='teams')
    name = models.CharField(max_length=60)
    join_code = FixedCharField(max_length=8, unique=True)
    active = models.BooleanField(default=True, db_index=True)
    created_by = user_fk('created_by_uid')
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'workshop_teams'
        unique_together = [('event', 'name')]


class WorkshopMembership(models.Model):
    pk = models.CompositePrimaryKey('event', 'user')
    event = models.ForeignKey(
        WorkshopEvent, db_column='event_id', on_delete=models.DO_NOTHING, related_name='memberships',
    )
    team = models.ForeignKey(
        WorkshopTeam, db_column='team_id', on_delete=models.DO_NOTHING, related_name='memberships',
    )
    user = user_fk(related_name='workshop_memberships')
    full_name = models.CharField(max_length=100)
    class_name = models.CharField(max_length=80)
    joined_at = models.DateTimeField(default=timezone.now)
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'workshop_memberships'


class CapiCoinTransaction(models.Model):
    id = uuid_pk()
    user = user_fk()
    attempt = models.ForeignKey(
        ActivityAttempt, db_column='attempt_id', null=True, blank=True, on_delete=models.DO_NOTHING,
    )
    competition_period = models.ForeignKey(
        CompetitionPeriod,
        db_column='competition_period_id',
        null=True,
        blank=True,
        on_delete=models.DO_NOTHING,
    )
    amount = models.IntegerField()
    base_amount = models.IntegerField(default=0)
    streak_multiplier_percent = models.IntegerField(default=100)
    streak_bonus = models.IntegerField(default=0)
    transaction_type = enum_field(CapiCoinTransactionType)
    reason = models.CharField(max_length=160)
    source_id = models.CharField(max_length=128, null=True, blank=True)
    phase_number = models.IntegerField(null=True, blank=True)
    class_group = enum_field(StudentClass, null=True)
    competition_week = models.DateField(null=True, blank=True, db_index=True)
    is_test = models.BooleanField(default=False, db_index=True)
    test_run_id = models.UUIDField(null=True, blank=True, db_index=True)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'capi_coin_transactions'


class PedagogicalBankLoad(models.Model):
    load_hash = models.CharField(max_length=64, primary_key=True)
    load_version = models.CharField(max_length=32)
    source_file = models.CharField(max_length=240)
    item_count = models.IntegerField()
    inserted_count = models.IntegerField(default=0)
    updated_count = models.IntegerField(default=0)
    ignored_count = models.IntegerField(default=0)
    rejected_count = models.IntegerField(default=0)
    imported_at = models.DateTimeField(default=timezone.now)

    class Meta:
        managed = MANAGED
        db_table = 'pedagogical_bank_loads'


class PedagogicalItem(models.Model):
    pk = models.CompositePrimaryKey('activity_id', 'version', 'item_id')
    activity_id = models.CharField(max_length=128)
    version = models.CharField(max_length=32)
    item_id = models.CharField(max_length=64)
    phase_number = models.IntegerField()
    item_type = enum_field(PedagogicalItemType)
    character_id = models.CharField(max_length=96, null=True, blank=True)
    difficulty = enum_field(PedagogicalDifficulty)
    stage = models.IntegerField(null=True, blank=True)
    path_condition = models.CharField(max_length=64, null=True, blank=True)
    public_payload = models.JSONField()
    secret_payload = models.JSONField()
    source_id = models.CharField(max_length=96)
    source_url = models.CharField(max_length=2048)
    # text[] no PostgreSQL. Não é usado pelas rotas já portadas.
    tags = ArrayField(models.TextField(), default=list)
    active = models.BooleanField(default=True)
    review_status = enum_field(PedagogicalReviewStatus, default=PedagogicalReviewStatus.PILOT_UNREVIEWED)
    origin = models.CharField(max_length=64)
    content_hash = models.CharField(max_length=64)
    load = models.ForeignKey(
        PedagogicalBankLoad, db_column='load_hash', to_field='load_hash', on_delete=models.DO_NOTHING,
    )
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'pedagogical_items'


class TestRun(models.Model):
    id = uuid_pk()
    created_by_uid = models.CharField(max_length=128)
    status = enum_field(TestRunStatus, default=TestRunStatus.ACTIVE, db_index=True)
    active_slot = models.CharField(max_length=16, null=True, blank=True, unique=True)
    duration_minutes = models.IntegerField()
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField(db_index=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    cleaned_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        managed = MANAGED
        db_table = 'test_runs'


class TestRunAudit(models.Model):
    id = uuid_pk()
    test_run_id = models.UUIDField()
    actor_uid = models.CharField(max_length=128)
    action = enum_field(TestRunAuditAction)
    details = models.JSONField(null=True, blank=True)
    created_at = created_at()

    class Meta:
        managed = MANAGED
        db_table = 'test_run_audit'


class LoadTestRun(models.Model):
    run_id = models.CharField(max_length=96, primary_key=True)
    status = models.CharField(max_length=32)
    requested_users = models.IntegerField()
    created_users = models.IntegerField(default=0)
    deleted_database_users = models.IntegerField(default=0)
    deleted_auth_users = models.IntegerField(default=0)
    metrics = models.JSONField(null=True, blank=True)
    started_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)
    cleaned_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        managed = MANAGED
        db_table = 'load_test_runs'



# ---------------------------------------------------------------------------
# Escolas: turmas, ranking por temporada e acesso aos produtos (dezembro/2026).
# Tabelas novas do Django (não existiam no SQL Connect).
# ---------------------------------------------------------------------------


class SchoolClass(models.Model):
    """Turma de uma escola. As turmas da mesma escola competem entre si."""
    id = uuid_pk()
    school = models.ForeignKey(School, db_column='school_id', on_delete=models.CASCADE, related_name='classes')
    name = models.CharField(max_length=60)
    grade = models.CharField(max_length=40, null=True, blank=True)
    shift = models.CharField(max_length=20, null=True, blank=True)
    active = models.BooleanField(default=True)
    created_by_uid = models.CharField(max_length=128, null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        db_table = 'school_classes'
        constraints = [models.UniqueConstraint(fields=['school', 'name'], name='school_classes_school_name_key')]
        ordering = ['name']


class RankingCadence(models.TextChoices):
    WEEKLY = 'WEEKLY'
    MONTHLY = 'MONTHLY'
    QUARTERLY = 'QUARTERLY'
    CUSTOM = 'CUSTOM'


class RankingSeasonStatus(models.TextChoices):
    DRAFT = 'DRAFT'
    ACTIVE = 'ACTIVE'
    CLOSED = 'CLOSED'


class ClassScoring(models.TextChoices):
    # Soma dos pontos dos alunos da turma.
    TOTAL = 'TOTAL'
    # Média por aluno cadastrado: turmas de tamanhos diferentes competem em pé de igualdade.
    AVERAGE = 'AVERAGE'


class SchoolRankingSeason(models.Model):
    """Temporada do ranking de uma escola (semana, mês, trimestre ou período livre).

    Os pontos vêm das moedas que os alunos da escola ganham na trilha durante a
    janela. Oficinas têm competição própria e não entram aqui.
    """
    id = uuid_pk()
    school = models.ForeignKey(School, db_column='school_id', on_delete=models.CASCADE, related_name='ranking_seasons')
    name = models.CharField(max_length=80)
    cadence = models.CharField(max_length=16, choices=RankingCadence.choices, default=RankingCadence.MONTHLY)
    class_scoring = models.CharField(max_length=16, choices=ClassScoring.choices, default=ClassScoring.TOTAL)
    status = models.CharField(
        max_length=16, choices=RankingSeasonStatus.choices, default=RankingSeasonStatus.DRAFT, db_index=True,
    )
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    # Prêmios definidos pela escola: [{"target": "STUDENT"|"CLASS", "position": 1, "description": "..."}]
    prizes = models.JSONField(default=list, blank=True)
    # Foto do resultado no encerramento, para o histórico não mudar depois.
    final_standings = models.JSONField(null=True, blank=True)
    created_by_uid = models.CharField(max_length=128, null=True, blank=True)
    closed_at = models.DateTimeField(null=True, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        db_table = 'school_ranking_seasons'
        ordering = ['-starts_at']
        indexes = [models.Index(fields=['school', 'status'], name='ranking_seasons_school_status')]


class Product(models.TextChoices):
    # Acesso ao sistema (trilhas, ranking, oficinas).
    SYSTEM = 'SYSTEM'
    # Acesso ao jogo Money Rank (Unity), vendido à parte.
    GAME = 'GAME'


class ProductEntitlement(models.Model):
    """Quem tem acesso a qual produto, e até quando.

    Sistema e jogo são vendidos separadamente: uma escola pode ter só o sistema,
    só o jogo ou os dois. A concessão vale para a escola inteira (school) ou para
    uma pessoa (user_uid). O modelo de negócios ainda está sendo definido; por
    isso há `plan` e `metadata` livres.
    """
    id = uuid_pk()
    product = models.CharField(max_length=16, choices=Product.choices)
    school = models.ForeignKey(
        School, db_column='school_id', null=True, blank=True, on_delete=models.CASCADE, related_name='entitlements',
    )
    user_uid = models.CharField(max_length=128, null=True, blank=True, db_index=True)
    plan = models.CharField(max_length=40, null=True, blank=True)
    starts_at = models.DateTimeField(default=timezone.now)
    ends_at = models.DateTimeField(null=True, blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_by_uid = models.CharField(max_length=128, null=True, blank=True)
    created_at = created_at()

    class Meta:
        db_table = 'product_entitlements'
        constraints = [
            models.CheckConstraint(
                condition=models.Q(school__isnull=False) | models.Q(user_uid__isnull=False),
                name='product_entitlements_owner_required',
            ),
        ]


class GameLink(models.Model):
    """Vínculo entre a conta do sistema e o jogo (reservado para a integração futura).

    O jogo pode ler o perfil e a capivara do aluno e devolver resultados por aqui.
    Nenhuma rota usa esta tabela ainda.
    """
    id = uuid_pk()
    user_uid = models.CharField(max_length=128, unique=True)
    game_player_id = models.CharField(max_length=128, null=True, blank=True, unique=True)
    linked_at = models.DateTimeField(null=True, blank=True)
    last_sync_at = models.DateTimeField(null=True, blank=True)
    # Dados do jogo que o sistema pode mostrar (nível, conquistas, saldo do jogo...).
    game_state = models.JSONField(default=dict, blank=True)
    created_at = created_at()
    updated_at = updated_at()

    class Meta:
        db_table = 'game_links'


class ConsentRecord(models.Model):
    """Aceite do termo de consentimento (LGPD) por aluno e versão do termo.

    Os alunos são menores: o responsável consente e o aluno assente. Guardamos
    quem declarou, a versão do texto e quando. Revogar não apaga o registro
    (fica a data), para manter a prova do que foi aceito e até quando.
    """
    id = uuid_pk()
    user_uid = models.CharField(max_length=128, db_index=True)
    term_version = models.CharField(max_length=40)
    guardian_name = models.CharField(max_length=120)
    guardian_relationship = models.CharField(max_length=40)
    guardian_consent = models.BooleanField(default=False)
    student_assent = models.BooleanField(default=False)
    research_use = models.BooleanField(default=False)
    accepted_at = models.DateTimeField(default=timezone.now)
    revoked_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'consent_records'
        indexes = [models.Index(fields=['user_uid', 'term_version'], name='consent_user_version_idx')]
