-- Camada de leitura para o Power BI.
--
-- Views no schema "analytics", separadas das tabelas da aplicação. Não expõem
-- e-mails de alunos nem dados de teste (is_test). Datas locais usam o fuso
-- America/Fortaleza. O script é idempotente: pode ser executado de novo após
-- cada mudança de esquema.
--
-- Uso (banco local ou Cloud SQL, com um usuário administrador):
--   psql "$DATABASE_URL" -f powerbi/analytics_views.sql
--
-- Depois crie o usuário de leitura do Power BI (senha definida por você):
--   CREATE ROLE powerbi_reader LOGIN PASSWORD '<defina>';
--   GRANT USAGE ON SCHEMA analytics TO powerbi_reader;
--   GRANT SELECT ON ALL TABLES IN SCHEMA analytics TO powerbi_reader;

CREATE SCHEMA IF NOT EXISTS analytics;

CREATE OR REPLACE VIEW analytics.dim_schools AS
SELECT
  school.id::text AS school_id,
  school.name AS school_name,
  school.city,
  school.state,
  school.active,
  school.created_at
FROM schools AS school;

CREATE OR REPLACE VIEW analytics.dim_students AS
SELECT
  account.firebase_uid AS student_uid,
  account.preferred_name,
  account.class_group::text AS class_group,
  account.school_id::text AS school_id,
  account.capi_coins,
  account.current_phase,
  account.current_streak,
  account.profile_completed,
  account.created_at,
  (account.created_at AT TIME ZONE 'America/Fortaleza')::date AS created_local_date
FROM users AS account
WHERE account.is_test = FALSE AND account.role::text = 'STUDENT';

CREATE OR REPLACE VIEW analytics.dim_teachers AS
SELECT
  account.firebase_uid AS teacher_uid,
  account.preferred_name,
  account.school_id::text AS school_id,
  account.is_admin
FROM users AS account
WHERE account.is_test = FALSE AND account.role::text = 'TEACHER';

CREATE OR REPLACE VIEW analytics.dim_competition_periods AS
SELECT
  period.id::text AS period_id,
  period.name AS period_name,
  period.scope::text AS scope,
  period.status::text AS status,
  period.starts_at,
  period.ends_at,
  period.closed_at
FROM competition_periods AS period;

CREATE OR REPLACE VIEW analytics.dim_workshops AS
SELECT
  event.id::text AS workshop_id,
  event.name AS workshop_name,
  event.status::text AS status,
  event.trail_key,
  event.school_id::text AS school_id,
  event.created_by_uid AS teacher_uid,
  event.competition_period_id::text AS period_id,
  event.created_at
FROM workshop_events AS event;

CREATE OR REPLACE VIEW analytics.fact_activity_attempts AS
SELECT
  attempt.id::text AS attempt_id,
  attempt.user_uid AS student_uid,
  attempt.activity_id,
  attempt.phase_number,
  attempt.score,
  attempt.correct_answers,
  attempt.wrong_answers,
  attempt.correct_answers + attempt.wrong_answers AS answered_items,
  attempt.passed,
  attempt.first_completion,
  attempt.reward_amount,
  attempt.reward_suppression_reason::text AS reward_suppression_reason,
  attempt.created_at,
  (attempt.created_at AT TIME ZONE 'America/Fortaleza')::date AS local_date,
  EXTRACT(HOUR FROM attempt.created_at AT TIME ZONE 'America/Fortaleza')::integer AS local_hour
FROM activity_attempts AS attempt
WHERE attempt.is_test = FALSE;

CREATE OR REPLACE VIEW analytics.fact_student_progress AS
SELECT
  progress.user_uid AS student_uid,
  progress.phase_number,
  progress.status::text AS status,
  progress.score,
  progress.attempts,
  progress.correct_answers,
  progress.wrong_answers,
  progress.started_at,
  progress.completed_at,
  EXTRACT(EPOCH FROM (progress.completed_at - progress.started_at))::integer AS seconds_to_complete
FROM student_progress AS progress
INNER JOIN users AS account ON account.firebase_uid = progress.user_uid
WHERE account.is_test = FALSE;

CREATE OR REPLACE VIEW analytics.fact_coin_transactions AS
SELECT
  movement.id::text AS transaction_id,
  movement.user_uid AS student_uid,
  movement.competition_period_id::text AS period_id,
  movement.transaction_type::text AS transaction_type,
  movement.amount,
  movement.base_amount,
  movement.streak_bonus,
  movement.phase_number,
  movement.class_group::text AS class_group,
  movement.created_at,
  (movement.created_at AT TIME ZONE 'America/Fortaleza')::date AS local_date
FROM capi_coin_transactions AS movement
WHERE movement.is_test = FALSE;

CREATE OR REPLACE VIEW analytics.fact_workshop_participation AS
SELECT
  membership.event_id::text AS workshop_id,
  membership.team_id::text AS team_id,
  team.name AS team_name,
  membership.user_uid AS student_uid,
  membership.class_name,
  membership.joined_at
FROM workshop_memberships AS membership
INNER JOIN workshop_teams AS team ON team.id = membership.team_id
INNER JOIN users AS account ON account.firebase_uid = membership.user_uid
WHERE account.is_test = FALSE;
