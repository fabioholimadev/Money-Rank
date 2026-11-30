-- Esquema do Money Rank criado pelo SQL Connect (dataconnect/schema/schema.gql).
-- Gerado por backend/django-api/scripts/dump_schema.py; não editar à mão.
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TYPE "activity_session_status" AS ENUM ('OPEN', 'SUBMITTED', 'EXPIRED');
CREATE TYPE "capi_coin_transaction_type" AS ENUM ('CONTENT_REWARD', 'ACTIVITY_REWARD', 'STREAK_BONUS', 'PURCHASE', 'ADMIN_ADJUSTMENT', 'ACTIVITY_REPEAT_REWARD', 'PERIOD_CLOSE_ADJUSTMENT');
CREATE TYPE "competition_period_scope" AS ENUM ('REGULAR', 'WORKSHOP');
CREATE TYPE "competition_period_status" AS ENUM ('DRAFT', 'SCHEDULED', 'ACTIVE', 'PAUSED', 'CLOSED');
CREATE TYPE "content_asset_type" AS ENUM ('VIDEO', 'SLIDES', 'DOCUMENT', 'SUMMARY', 'EXTERNAL_LINK');
CREATE TYPE "editorial_entity_type" AS ENUM ('LEARNING_MODULE', 'ACTIVITY_DEFINITION', 'RESEARCH_REVIEW');
CREATE TYPE "editorial_status" AS ENUM ('DRAFT', 'IN_REVIEW', 'PUBLISHED', 'ARCHIVED');
CREATE TYPE "pedagogical_difficulty" AS ENUM ('EASY', 'MEDIUM', 'HARD');
CREATE TYPE "pedagogical_item_type" AS ENUM ('QUESTION', 'DECISION', 'PATH', 'CARD');
CREATE TYPE "pedagogical_review_status" AS ENUM ('PILOT_UNREVIEWED', 'TECHNICALLY_APPROVED', 'PEDAGOGICALLY_APPROVED', 'FULLY_APPROVED');
CREATE TYPE "professional_avatar" AS ENUM ('CAPI_CIENTISTA', 'CAPI_PROFESSORA', 'CAPI_PROGRAMADORA', 'CAPI_ECONOMISTA', 'CAPI_MEDICA', 'CAPI_ENGENHEIRA');
CREATE TYPE "progress_status" AS ENUM ('NOT_STARTED', 'IN_PROGRESS', 'COMPLETED');
CREATE TYPE "research_review_status" AS ENUM ('PENDING_TEACHER_REVIEW', 'TEACHER_APPROVED', 'REJECTED');
CREATE TYPE "reward_suppression_reason" AS ENUM ('NONE', 'RATE_LIMIT', 'DAILY_LIMIT');
CREATE TYPE "student_class" AS ENUM ('THIRD_DSA', 'THIRD_DSB');
CREATE TYPE "test_run_audit_action" AS ENUM ('ACTIVATED', 'SESSION_STARTED', 'SUBMITTED', 'ENDED', 'CLEANED');
CREATE TYPE "test_run_status" AS ENUM ('ACTIVE', 'ENDED', 'EXPIRED', 'CLEANED');
CREATE TYPE "user_role" AS ENUM ('STUDENT', 'TEACHER');
CREATE TYPE "workshop_status" AS ENUM ('DRAFT', 'ACTIVE', 'CLOSED');

CREATE TABLE "activity_attempts" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "activity_session_id" uuid,
  "user_uid" character varying(128) NOT NULL,
  "activity_id" character varying(128) NOT NULL,
  "correct_answers" integer NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "first_completion" boolean NOT NULL,
  "is_test" boolean DEFAULT false NOT NULL,
  "passed" boolean NOT NULL,
  "phase_number" integer NOT NULL,
  "reward_amount" integer DEFAULT 0 NOT NULL,
  "reward_base" integer DEFAULT 0 NOT NULL,
  "reward_limit_reached" boolean DEFAULT false NOT NULL,
  "reward_suppression_reason" reward_suppression_reason DEFAULT 'NONE'::reward_suppression_reason NOT NULL,
  "score" integer NOT NULL,
  "streak_bonus" integer DEFAULT 0 NOT NULL,
  "streak_multiplier_percent" integer DEFAULT 100 NOT NULL,
  "test_run_id" uuid,
  "wrong_answers" integer NOT NULL
);
CREATE TABLE "activity_definition_versions" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "activity_key" character varying(96) NOT NULL,
  "change_summary" character varying(240) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "payload" jsonb NOT NULL,
  "phase_number" integer NOT NULL,
  "publication_key" character varying(96),
  "published_at" timestamp with time zone,
  "published_by_uid" character varying(128),
  "status" editorial_status DEFAULT 'DRAFT'::editorial_status NOT NULL,
  "title" character varying(140) NOT NULL,
  "updated_at" timestamp with time zone NOT NULL,
  "version" integer NOT NULL
);
CREATE TABLE "activity_sessions" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "user_uid" character varying(128) NOT NULL,
  "activity_id" character varying(128) NOT NULL,
  "answer_key" jsonb NOT NULL,
  "content_version" character varying(32) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "expires_at" timestamp with time zone NOT NULL,
  "is_test" boolean DEFAULT false NOT NULL,
  "phase_number" integer NOT NULL,
  "public_payload" jsonb NOT NULL,
  "status" activity_session_status DEFAULT 'OPEN'::activity_session_status NOT NULL,
  "submitted_at" timestamp with time zone,
  "test_run_id" uuid,
  "updated_at" timestamp with time zone NOT NULL,
  "variant_id" character varying(128)
);
CREATE TABLE "capi_coin_transactions" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "attempt_id" uuid,
  "competition_period_id" uuid,
  "user_uid" character varying(128) NOT NULL,
  "amount" integer NOT NULL,
  "base_amount" integer DEFAULT 0 NOT NULL,
  "class_group" student_class,
  "competition_week" date,
  "created_at" timestamp with time zone NOT NULL,
  "is_test" boolean DEFAULT false NOT NULL,
  "phase_number" integer,
  "reason" character varying(160) NOT NULL,
  "source_id" character varying(128),
  "streak_bonus" integer DEFAULT 0 NOT NULL,
  "streak_multiplier_percent" integer DEFAULT 100 NOT NULL,
  "test_run_id" uuid,
  "transaction_type" capi_coin_transaction_type NOT NULL
);
CREATE TABLE "competition_periods" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "active_slot" character varying(16),
  "closed_at" timestamp with time zone,
  "created_at" timestamp with time zone NOT NULL,
  "ends_at" timestamp with time zone NOT NULL,
  "name" character varying(80) NOT NULL,
  "paused_at" timestamp with time zone,
  "period_key" character varying(96),
  "schedule" jsonb,
  "starts_at" timestamp with time zone NOT NULL,
  "status" competition_period_status DEFAULT 'DRAFT'::competition_period_status NOT NULL,
  "time_zone" character varying(64) DEFAULT 'America/Fortaleza'::character varying NOT NULL,
  "updated_at" timestamp with time zone NOT NULL,
  "scope" competition_period_scope DEFAULT 'REGULAR'::competition_period_scope NOT NULL
);
CREATE TABLE "content_assets" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "asset_type" content_asset_type NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "display_name" character varying(160) NOT NULL,
  "entity_id" uuid NOT NULL,
  "entity_type" editorial_entity_type NOT NULL,
  "mime_type" character varying(120),
  "sha256" character varying(64),
  "size_bytes" bigint,
  "storage_path" character varying(512),
  "url" character varying(2048) NOT NULL
);
CREATE TABLE "economy_config" (
  "config_key" character varying(32) NOT NULL,
  "first_activity_reward" integer DEFAULT 100 NOT NULL,
  "first_content_reward" integer DEFAULT 20 NOT NULL,
  "minimum_rewarded_attempt_interval_seconds" integer DEFAULT 30 NOT NULL,
  "repeat_activity_reward" integer DEFAULT 20 NOT NULL,
  "rewarded_repeat_limit_per_day" integer,
  "streak_tier_3_percent" integer DEFAULT 110 NOT NULL,
  "streak_tier_5_percent" integer DEFAULT 120 NOT NULL,
  "streak_tier_7_percent" integer DEFAULT 130 NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "editorial_audit_log" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "action" character varying(32) NOT NULL,
  "actor_uid" character varying(128) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "details" jsonb,
  "entity_id" uuid NOT NULL,
  "entity_key" character varying(96) NOT NULL,
  "entity_type" editorial_entity_type NOT NULL,
  "summary" character varying(240) NOT NULL,
  "version" integer NOT NULL
);
CREATE TABLE "learning_module_versions" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "change_summary" character varying(240) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "module_key" character varying(64) NOT NULL,
  "payload" jsonb NOT NULL,
  "phase_number" integer NOT NULL,
  "publication_key" character varying(64),
  "published_at" timestamp with time zone,
  "published_by_uid" character varying(128),
  "status" editorial_status DEFAULT 'DRAFT'::editorial_status NOT NULL,
  "title" character varying(140) NOT NULL,
  "updated_at" timestamp with time zone NOT NULL,
  "version" integer NOT NULL
);
CREATE TABLE "load_test_runs" (
  "run_id" character varying(96) NOT NULL,
  "cleaned_at" timestamp with time zone,
  "completed_at" timestamp with time zone,
  "created_users" integer DEFAULT 0 NOT NULL,
  "deleted_auth_users" integer DEFAULT 0 NOT NULL,
  "deleted_database_users" integer DEFAULT 0 NOT NULL,
  "metrics" jsonb,
  "requested_users" integer NOT NULL,
  "started_at" timestamp with time zone NOT NULL,
  "status" character varying(32) NOT NULL
);
CREATE TABLE "pedagogical_bank_loads" (
  "load_hash" character varying(64) NOT NULL,
  "ignored_count" integer DEFAULT 0 NOT NULL,
  "imported_at" timestamp with time zone NOT NULL,
  "inserted_count" integer DEFAULT 0 NOT NULL,
  "item_count" integer NOT NULL,
  "load_version" character varying(32) NOT NULL,
  "rejected_count" integer DEFAULT 0 NOT NULL,
  "source_file" character varying(240) NOT NULL,
  "updated_count" integer DEFAULT 0 NOT NULL
);
CREATE TABLE "pedagogical_items" (
  "activity_id" character varying(128) NOT NULL,
  "version" character varying(32) NOT NULL,
  "item_id" character varying(64) NOT NULL,
  "load_hash" character varying(64) NOT NULL,
  "active" boolean DEFAULT true NOT NULL,
  "character_id" character varying(96),
  "content_hash" character varying(64) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "difficulty" pedagogical_difficulty NOT NULL,
  "item_type" pedagogical_item_type NOT NULL,
  "origin" character varying(64) NOT NULL,
  "path_condition" character varying(64),
  "phase_number" integer NOT NULL,
  "public_payload" jsonb NOT NULL,
  "review_status" pedagogical_review_status DEFAULT 'PILOT_UNREVIEWED'::pedagogical_review_status NOT NULL,
  "secret_payload" jsonb NOT NULL,
  "source_id" character varying(96) NOT NULL,
  "source_url" character varying(2048) NOT NULL,
  "stage" integer,
  "tags" text[] NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "research_reviews" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "activity_key" character varying(96) NOT NULL,
  "claim" text NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "fact_key" character varying(96) NOT NULL,
  "proposed_by" character varying(32) NOT NULL,
  "review_notes" text,
  "reviewed_at" timestamp with time zone,
  "reviewed_by_uid" character varying(128),
  "source_url" character varying(2048) NOT NULL,
  "status" research_review_status DEFAULT 'PENDING_TEACHER_REVIEW'::research_review_status NOT NULL,
  "title" character varying(180) NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "school_staff_invites" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "school_id" uuid NOT NULL,
  "accepted_at" timestamp with time zone,
  "created_at" timestamp with time zone NOT NULL,
  "email" character varying(320) NOT NULL,
  "invited_by_uid" character varying(128) NOT NULL
);
CREATE TABLE "schools" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "active" boolean DEFAULT true NOT NULL,
  "city" character varying(80),
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128),
  "name" character varying(120) NOT NULL,
  "state" character varying(2),
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "student_progress" (
  "user_uid" character varying(128) NOT NULL,
  "phase_number" integer NOT NULL,
  "attempts" integer DEFAULT 0 NOT NULL,
  "completed_at" timestamp with time zone,
  "correct_answers" integer DEFAULT 0 NOT NULL,
  "score" integer DEFAULT 0 NOT NULL,
  "started_at" timestamp with time zone,
  "status" progress_status DEFAULT 'NOT_STARTED'::progress_status NOT NULL,
  "updated_at" timestamp with time zone NOT NULL,
  "wrong_answers" integer DEFAULT 0 NOT NULL
);
CREATE TABLE "test_run_audit" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "action" test_run_audit_action NOT NULL,
  "actor_uid" character varying(128) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "details" jsonb,
  "test_run_id" uuid NOT NULL
);
CREATE TABLE "test_runs" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "active_slot" character varying(16),
  "cleaned_at" timestamp with time zone,
  "created_at" timestamp with time zone NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "duration_minutes" integer NOT NULL,
  "ended_at" timestamp with time zone,
  "ends_at" timestamp with time zone NOT NULL,
  "starts_at" timestamp with time zone NOT NULL,
  "status" test_run_status DEFAULT 'ACTIVE'::test_run_status NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "users" (
  "firebase_uid" character varying(128) NOT NULL,
  "avatar_id" professional_avatar,
  "avatar_url" character varying(2048),
  "capi_coins" integer DEFAULT 0 NOT NULL,
  "class_group" student_class,
  "created_at" timestamp with time zone NOT NULL,
  "current_phase" integer DEFAULT 0 NOT NULL,
  "current_streak" integer DEFAULT 0 NOT NULL,
  "email" character varying(320) NOT NULL,
  "is_test" boolean DEFAULT false NOT NULL,
  "last_streak_date" date,
  "origin" character varying(32),
  "preferred_name" character varying(40) NOT NULL,
  "profile_completed" boolean DEFAULT false NOT NULL,
  "role" user_role DEFAULT 'STUDENT'::user_role NOT NULL,
  "test_run_id" character varying(96),
  "updated_at" timestamp with time zone NOT NULL,
  "school_id" uuid,
  "is_admin" boolean DEFAULT false NOT NULL
);
CREATE TABLE "workshop_events" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "competition_period_id" uuid NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "name" character varying(100) NOT NULL,
  "status" workshop_status DEFAULT 'DRAFT'::workshop_status NOT NULL,
  "trail_key" character varying(64) DEFAULT 'ciencia-delas'::character varying NOT NULL,
  "updated_at" timestamp with time zone NOT NULL,
  "school_id" uuid
);
CREATE TABLE "workshop_memberships" (
  "event_id" uuid NOT NULL,
  "user_uid" character varying(128) NOT NULL,
  "team_id" uuid NOT NULL,
  "class_name" character varying(80) NOT NULL,
  "full_name" character varying(100) NOT NULL,
  "joined_at" timestamp with time zone NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);
CREATE TABLE "workshop_teams" (
  "id" uuid DEFAULT uuid_generate_v4() NOT NULL,
  "created_by_uid" character varying(128) NOT NULL,
  "event_id" uuid NOT NULL,
  "active" boolean DEFAULT true NOT NULL,
  "created_at" timestamp with time zone NOT NULL,
  "join_code" character(8) NOT NULL,
  "name" character varying(60) NOT NULL,
  "updated_at" timestamp with time zone NOT NULL
);

ALTER TABLE "activity_attempts" ADD CONSTRAINT "activity_attempts_pkey" PRIMARY KEY (id);
ALTER TABLE "activity_definition_versions" ADD CONSTRAINT "activity_definition_versions_pkey" PRIMARY KEY (id);
ALTER TABLE "activity_sessions" ADD CONSTRAINT "activity_sessions_pkey" PRIMARY KEY (id);
ALTER TABLE "capi_coin_transactions" ADD CONSTRAINT "capi_coin_transactions_pkey" PRIMARY KEY (id);
ALTER TABLE "competition_periods" ADD CONSTRAINT "competition_periods_pkey" PRIMARY KEY (id);
ALTER TABLE "content_assets" ADD CONSTRAINT "content_assets_pkey" PRIMARY KEY (id);
ALTER TABLE "economy_config" ADD CONSTRAINT "economy_config_pkey" PRIMARY KEY (config_key);
ALTER TABLE "editorial_audit_log" ADD CONSTRAINT "editorial_audit_log_pkey" PRIMARY KEY (id);
ALTER TABLE "learning_module_versions" ADD CONSTRAINT "learning_module_versions_pkey" PRIMARY KEY (id);
ALTER TABLE "load_test_runs" ADD CONSTRAINT "load_test_runs_pkey" PRIMARY KEY (run_id);
ALTER TABLE "pedagogical_bank_loads" ADD CONSTRAINT "pedagogical_bank_loads_pkey" PRIMARY KEY (load_hash);
ALTER TABLE "pedagogical_items" ADD CONSTRAINT "pedagogical_items_pkey" PRIMARY KEY (activity_id, version, item_id);
ALTER TABLE "research_reviews" ADD CONSTRAINT "research_reviews_pkey" PRIMARY KEY (id);
ALTER TABLE "school_staff_invites" ADD CONSTRAINT "school_staff_invites_pkey" PRIMARY KEY (id);
ALTER TABLE "schools" ADD CONSTRAINT "schools_pkey" PRIMARY KEY (id);
ALTER TABLE "student_progress" ADD CONSTRAINT "student_progress_pkey" PRIMARY KEY (user_uid, phase_number);
ALTER TABLE "test_run_audit" ADD CONSTRAINT "test_run_audit_pkey" PRIMARY KEY (id);
ALTER TABLE "test_runs" ADD CONSTRAINT "test_runs_pkey" PRIMARY KEY (id);
ALTER TABLE "users" ADD CONSTRAINT "users_pkey" PRIMARY KEY (firebase_uid);
ALTER TABLE "workshop_events" ADD CONSTRAINT "workshop_events_pkey" PRIMARY KEY (id);
ALTER TABLE "workshop_memberships" ADD CONSTRAINT "workshop_memberships_pkey" PRIMARY KEY (event_id, user_uid);
ALTER TABLE "workshop_teams" ADD CONSTRAINT "workshop_teams_pkey" PRIMARY KEY (id);

ALTER TABLE "activity_attempts" ADD CONSTRAINT "activity_attempts_activity_session_id_fkey" FOREIGN KEY (activity_session_id) REFERENCES activity_sessions(id) ON DELETE SET NULL;
ALTER TABLE "activity_attempts" ADD CONSTRAINT "activity_attempts_user_uid_fkey" FOREIGN KEY (user_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "activity_sessions" ADD CONSTRAINT "activity_sessions_user_uid_fkey" FOREIGN KEY (user_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "capi_coin_transactions" ADD CONSTRAINT "capi_coin_transactions_attempt_id_fkey" FOREIGN KEY (attempt_id) REFERENCES activity_attempts(id) ON DELETE SET NULL;
ALTER TABLE "capi_coin_transactions" ADD CONSTRAINT "capi_coin_transactions_competition_period_id_fkey" FOREIGN KEY (competition_period_id) REFERENCES competition_periods(id) ON DELETE SET NULL;
ALTER TABLE "capi_coin_transactions" ADD CONSTRAINT "capi_coin_transactions_user_uid_fkey" FOREIGN KEY (user_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "pedagogical_items" ADD CONSTRAINT "pedagogical_items_load_hash_fkey" FOREIGN KEY (load_hash) REFERENCES pedagogical_bank_loads(load_hash) ON DELETE CASCADE;
ALTER TABLE "school_staff_invites" ADD CONSTRAINT "school_staff_invites_school_id_fkey" FOREIGN KEY (school_id) REFERENCES schools(id) ON DELETE CASCADE;
ALTER TABLE "student_progress" ADD CONSTRAINT "student_progress_user_uid_fkey" FOREIGN KEY (user_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "users" ADD CONSTRAINT "users_school_id_fkey" FOREIGN KEY (school_id) REFERENCES schools(id) ON DELETE SET NULL;
ALTER TABLE "workshop_events" ADD CONSTRAINT "workshop_events_competition_period_id_fkey" FOREIGN KEY (competition_period_id) REFERENCES competition_periods(id) ON DELETE CASCADE;
ALTER TABLE "workshop_events" ADD CONSTRAINT "workshop_events_created_by_uid_fkey" FOREIGN KEY (created_by_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "workshop_events" ADD CONSTRAINT "workshop_events_school_id_fkey" FOREIGN KEY (school_id) REFERENCES schools(id) ON DELETE SET NULL;
ALTER TABLE "workshop_memberships" ADD CONSTRAINT "workshop_memberships_event_id_fkey" FOREIGN KEY (event_id) REFERENCES workshop_events(id) ON DELETE CASCADE;
ALTER TABLE "workshop_memberships" ADD CONSTRAINT "workshop_memberships_team_id_fkey" FOREIGN KEY (team_id) REFERENCES workshop_teams(id) ON DELETE CASCADE;
ALTER TABLE "workshop_memberships" ADD CONSTRAINT "workshop_memberships_user_uid_fkey" FOREIGN KEY (user_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "workshop_teams" ADD CONSTRAINT "workshop_teams_created_by_uid_fkey" FOREIGN KEY (created_by_uid) REFERENCES users(firebase_uid) ON DELETE CASCADE;
ALTER TABLE "workshop_teams" ADD CONSTRAINT "workshop_teams_event_id_fkey" FOREIGN KEY (event_id) REFERENCES workshop_events(id) ON DELETE CASCADE;

CREATE INDEX "activity_attempts_activitySessionId_idx" ON activity_attempts USING btree (activity_session_id);
CREATE UNIQUE INDEX "activity_attempts_activitySessionId_uidx" ON activity_attempts USING btree (activity_session_id);
CREATE INDEX "activity_attempts_createdAt_userUid_idx" ON activity_attempts USING btree (created_at DESC, user_uid);
CREATE INDEX "activity_attempts_isTest_idx" ON activity_attempts USING btree (is_test);
CREATE INDEX "activity_attempts_testRunId_idx" ON activity_attempts USING btree (test_run_id);
CREATE INDEX "activity_attempts_userUid_idx" ON activity_attempts USING btree (user_uid);
CREATE INDEX "activity_attempts_userUid_phaseNumber_createdAt_idx" ON activity_attempts USING btree (user_uid, phase_number, created_at DESC);
CREATE INDEX "activity_definition_versions_activityKey_status_version_idx" ON activity_definition_versions USING btree (activity_key, status, version DESC);
CREATE UNIQUE INDEX "activity_definition_versions_activityKey_version_uidx" ON activity_definition_versions USING btree (activity_key, version);
CREATE UNIQUE INDEX "activity_definition_versions_publicationKey_uidx" ON activity_definition_versions USING btree (publication_key);
CREATE INDEX "activity_sessions_expiresAt_idx" ON activity_sessions USING btree (expires_at);
CREATE INDEX "activity_sessions_isTest_idx" ON activity_sessions USING btree (is_test);
CREATE INDEX activity_sessions_status_idx ON activity_sessions USING btree (status);
CREATE INDEX "activity_sessions_testRunId_idx" ON activity_sessions USING btree (test_run_id);
CREATE INDEX "activity_sessions_userUid_idx" ON activity_sessions USING btree (user_uid);
CREATE INDEX "activity_sessions_userUid_status_createdAt_idx" ON activity_sessions USING btree (user_uid, status, created_at DESC);
CREATE INDEX "capi_coin_transactions_attemptId_idx" ON capi_coin_transactions USING btree (attempt_id);
CREATE INDEX "capi_coin_transactions_competitionPeriodId_idx" ON capi_coin_transactions USING btree (competition_period_id);
CREATE INDEX "capi_coin_transactions_competitionPeriodId_userUid_idx" ON capi_coin_transactions USING btree (competition_period_id, user_uid);
CREATE INDEX "capi_coin_transactions_competitionWeek_idx" ON capi_coin_transactions USING btree (competition_week);
CREATE INDEX "capi_coin_transactions_isTest_idx" ON capi_coin_transactions USING btree (is_test);
CREATE INDEX "capi_coin_transactions_testRunId_idx" ON capi_coin_transactions USING btree (test_run_id);
CREATE INDEX "capi_coin_transactions_userUid_createdAt_idx" ON capi_coin_transactions USING btree (user_uid, created_at DESC);
CREATE INDEX "capi_coin_transactions_userUid_idx" ON capi_coin_transactions USING btree (user_uid);
CREATE UNIQUE INDEX "competition_periods_activeSlot_uidx" ON competition_periods USING btree (active_slot);
CREATE UNIQUE INDEX "competition_periods_periodKey_uidx" ON competition_periods USING btree (period_key);
CREATE INDEX competition_periods_scope_idx ON competition_periods USING btree (scope);
CREATE INDEX "competition_periods_status_startsAt_idx" ON competition_periods USING btree (status, starts_at);
CREATE INDEX "content_assets_entityType_entityId_idx" ON content_assets USING btree (entity_type, entity_id);
CREATE INDEX "editorial_audit_log_entityType_entityId_createdAt_idx" ON editorial_audit_log USING btree (entity_type, entity_id, created_at DESC);
CREATE INDEX "learning_module_versions_moduleKey_status_version_idx" ON learning_module_versions USING btree (module_key, status, version DESC);
CREATE UNIQUE INDEX "learning_module_versions_moduleKey_version_uidx" ON learning_module_versions USING btree (module_key, version);
CREATE UNIQUE INDEX "learning_module_versions_publicationKey_uidx" ON learning_module_versions USING btree (publication_key);
CREATE INDEX "pedagogical_items_activityId_active_difficulty_idx" ON pedagogical_items USING btree (activity_id, active, difficulty);
CREATE INDEX "pedagogical_items_activityId_characterId_difficulty_idx" ON pedagogical_items USING btree (activity_id, character_id, difficulty);
CREATE INDEX "pedagogical_items_loadHash_idx" ON pedagogical_items USING btree (load_hash);
CREATE INDEX "research_reviews_status_createdAt_idx" ON research_reviews USING btree (status, created_at DESC);
CREATE UNIQUE INDEX school_staff_invites_email_uidx ON school_staff_invites USING btree (email);
CREATE INDEX "school_staff_invites_schoolId_idx" ON school_staff_invites USING btree (school_id);
CREATE INDEX schools_active_idx ON schools USING btree (active);
CREATE UNIQUE INDEX schools_name_uidx ON schools USING btree (name);
CREATE INDEX student_progress_status_idx ON student_progress USING btree (status);
CREATE INDEX "student_progress_userUid_idx" ON student_progress USING btree (user_uid);
CREATE INDEX "student_progress_userUid_updatedAt_idx" ON student_progress USING btree (user_uid, updated_at DESC);
CREATE INDEX "test_run_audit_testRunId_createdAt_idx" ON test_run_audit USING btree (test_run_id, created_at);
CREATE UNIQUE INDEX "test_runs_activeSlot_uidx" ON test_runs USING btree (active_slot);
CREATE INDEX "test_runs_createdByUid_createdAt_idx" ON test_runs USING btree (created_by_uid, created_at DESC);
CREATE INDEX "test_runs_endsAt_idx" ON test_runs USING btree (ends_at);
CREATE INDEX test_runs_status_idx ON test_runs USING btree (status);
CREATE INDEX "users_classGroup_idx" ON users USING btree (class_group);
CREATE UNIQUE INDEX users_email_uidx ON users USING btree (email);
CREATE INDEX users_role_idx ON users USING btree (role);
CREATE INDEX "users_schoolId_idx" ON users USING btree (school_id);
CREATE INDEX "users_testRunId_idx" ON users USING btree (test_run_id);
CREATE INDEX "workshop_events_competitionPeriodId_idx" ON workshop_events USING btree (competition_period_id);
CREATE UNIQUE INDEX "workshop_events_competitionPeriodId_uidx" ON workshop_events USING btree (competition_period_id);
CREATE INDEX "workshop_events_createdByUid_idx" ON workshop_events USING btree (created_by_uid);
CREATE INDEX "workshop_events_schoolId_idx" ON workshop_events USING btree (school_id);
CREATE INDEX "workshop_events_status_createdAt_idx" ON workshop_events USING btree (status, created_at DESC);
CREATE INDEX workshop_events_status_idx ON workshop_events USING btree (status);
CREATE INDEX "workshop_memberships_eventId_idx" ON workshop_memberships USING btree (event_id);
CREATE INDEX "workshop_memberships_teamId_idx" ON workshop_memberships USING btree (team_id);
CREATE INDEX "workshop_memberships_teamId_joinedAt_idx" ON workshop_memberships USING btree (team_id, joined_at);
CREATE INDEX "workshop_memberships_userUid_idx" ON workshop_memberships USING btree (user_uid);
CREATE INDEX workshop_teams_active_idx ON workshop_teams USING btree (active);
CREATE INDEX "workshop_teams_createdByUid_idx" ON workshop_teams USING btree (created_by_uid);
CREATE INDEX "workshop_teams_eventId_createdAt_idx" ON workshop_teams USING btree (event_id, created_at);
CREATE INDEX "workshop_teams_eventId_idx" ON workshop_teams USING btree (event_id);
CREATE UNIQUE INDEX "workshop_teams_eventId_name_uidx" ON workshop_teams USING btree (event_id, name);
CREATE UNIQUE INDEX "workshop_teams_joinCode_uidx" ON workshop_teams USING btree (join_code);
