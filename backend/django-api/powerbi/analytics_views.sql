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
  (account.created_at AT TIME ZONE 'America/Fortaleza')::date AS created_local_date,
  account.school_class_id::text AS school_class_id,
  school_class.name AS class_name
FROM users AS account
LEFT JOIN school_classes AS school_class ON school_class.id = account.school_class_id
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
  (movement.created_at AT TIME ZONE 'America/Fortaleza')::date AS local_date,
  account.school_id::text AS school_id,
  account.school_class_id::text AS school_class_id,
  COALESCE(period.scope::text = 'WORKSHOP', FALSE) AS is_workshop
FROM capi_coin_transactions AS movement
INNER JOIN users AS account ON account.firebase_uid = movement.user_uid
LEFT JOIN competition_periods AS period ON period.id = movement.competition_period_id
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

-- Escolas: turmas e temporadas do ranking (dezembro/2026).

CREATE OR REPLACE VIEW analytics.dim_school_classes AS
SELECT
  school_class.id::text AS school_class_id,
  school_class.school_id::text AS school_id,
  school_class.name AS class_name,
  school_class.grade,
  school_class.shift,
  school_class.active,
  school_class.created_at
FROM school_classes AS school_class;

CREATE OR REPLACE VIEW analytics.dim_ranking_seasons AS
SELECT
  season.id::text AS season_id,
  season.school_id::text AS school_id,
  season.name AS season_name,
  season.cadence,
  season.class_scoring,
  season.status,
  season.starts_at,
  season.ends_at,
  (season.starts_at AT TIME ZONE 'America/Fortaleza')::date AS starts_local_date,
  ((season.ends_at AT TIME ZONE 'America/Fortaleza') - INTERVAL '1 second')::date AS ends_local_date,
  jsonb_array_length(COALESCE(season.prizes::jsonb, '[]'::jsonb)) AS prize_count
FROM school_ranking_seasons AS season
WHERE season.status <> 'DRAFT';

-- Pontos de cada aluno em cada temporada da própria escola, pela mesma regra do
-- ranking da API: moedas positivas na janela, sem teste e sem oficinas.
CREATE OR REPLACE VIEW analytics.fact_season_points AS
SELECT
  season.id::text AS season_id,
  season.school_id::text AS school_id,
  account.firebase_uid AS student_uid,
  account.school_class_id::text AS school_class_id,
  COALESCE(SUM(movement.amount) FILTER (WHERE movement.id IS NOT NULL), 0)::integer AS season_points,
  COUNT(movement.id)::integer AS rewarded_actions
FROM school_ranking_seasons AS season
INNER JOIN users AS account
  ON account.school_id = season.school_id
  AND account.role::text = 'STUDENT'
  AND account.is_test = FALSE
  AND account.profile_completed = TRUE
LEFT JOIN capi_coin_transactions AS movement
  ON movement.user_uid = account.firebase_uid
  AND movement.amount > 0
  AND movement.is_test = FALSE
  AND movement.created_at >= season.starts_at
  AND movement.created_at < season.ends_at
  AND NOT EXISTS (
    SELECT 1 FROM competition_periods AS period
    WHERE period.id = movement.competition_period_id AND period.scope::text = 'WORKSHOP'
  )
WHERE season.status <> 'DRAFT'
GROUP BY season.id, season.school_id, account.firebase_uid, account.school_class_id;

-- Termo de consentimento (LGPD): aceite vigente de cada aluno, sem nome do
-- responsável. Para a pesquisa, use só alunos com research_consent = TRUE
-- (junte com dim_students por student_uid). Alunos sem linha aqui não aceitaram.
-- Traz o aceite mais recente não revogado; se o termo mudar de versão, filtre
-- term_version no Power BI pela versão vigente (CONSENT_TERM_VERSION).
CREATE OR REPLACE VIEW analytics.dim_student_consent AS
SELECT DISTINCT ON (record.user_uid)
  record.user_uid AS student_uid,
  record.term_version,
  record.guardian_relationship,
  record.guardian_consent,
  record.student_assent,
  record.research_use AS research_consent,
  record.accepted_at,
  (record.accepted_at AT TIME ZONE 'America/Fortaleza')::date AS accepted_local_date
FROM consent_records AS record
INNER JOIN users AS account
  ON account.firebase_uid = record.user_uid
  AND account.is_test = FALSE
  AND account.role::text = 'STUDENT'
WHERE record.revoked_at IS NULL
ORDER BY record.user_uid, record.accepted_at DESC;
