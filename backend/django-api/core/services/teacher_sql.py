"""SQL copiado sem alteração de dataconnect/connector (queries.gql e mutations.gql).

Períodos do professor, modo de teste e diagnóstico. Os parâmetros $N viraram %(pN)s e o % literal virou %%,
como pede o psycopg. Gerado por script; não editar à mão.
"""

# GetTeacherTestRun.testRun — params: [$actorUid]
GET_TEACHER_TEST_RUN_TEST_RUN = """
SELECT
  run.id,
  run.created_by_uid AS "createdByUid",
  CASE
    WHEN run.status = 'ACTIVE' AND run.ends_at <= CURRENT_TIMESTAMP
      THEN 'EXPIRED'
    ELSE run.status::text
  END AS "status",
  run.duration_minutes AS "durationMinutes",
  run.starts_at AS "startsAt",
  run.ends_at AS "endsAt",
  run.ended_at AS "endedAt",
  run.cleaned_at AS "cleanedAt",
  run.created_at AS "createdAt",
  run.updated_at AS "updatedAt",
  (
    SELECT COUNT(*)::integer
    FROM activity_sessions AS session
    WHERE session.test_run_id = run.id AND session.is_test = TRUE
  ) AS "sessionCount",
  (
    SELECT COUNT(*)::integer
    FROM activity_attempts AS attempt
    WHERE attempt.test_run_id = run.id AND attempt.is_test = TRUE
  ) AS "attemptCount",
  (
    SELECT COUNT(*)::integer
    FROM test_run_audit AS audit
    WHERE audit.test_run_id = run.id
  ) AS "auditCount",
  (
    SELECT audit.action::text
    FROM test_run_audit AS audit
    WHERE audit.test_run_id = run.id
    ORDER BY audit.created_at DESC
    LIMIT 1
  ) AS "latestAuditAction"
FROM test_runs AS run
INNER JOIN users AS teacher
  ON teacher.firebase_uid = run.created_by_uid
WHERE
  run.created_by_uid = %(p1)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
ORDER BY run.created_at DESC
LIMIT 1
    
"""

# GetPedagogicalBankStatus.counts — params: []
GET_PEDAGOGICAL_BANK_STATUS_COUNTS = """
SELECT
  activity_id AS "activityId",
  COUNT(*)::integer AS "totalItems",
  COUNT(*) FILTER (WHERE active = TRUE)::integer AS "activeItems"
FROM pedagogical_items
GROUP BY activity_id
ORDER BY activity_id
    
"""

# CreateTeacherCompetitionPeriod.createdPeriod — params: [$periodId, $name, $startsAt, $endsAt, $status, $actorUid]
CREATE_TEACHER_COMPETITION_PERIOD_CREATED_PERIOD = """
INSERT INTO competition_periods (
  id, name, status, active_slot, starts_at, ends_at,
  created_at, updated_at
)
SELECT
  %(p1)s::uuid,
  BTRIM(%(p2)s),
  %(p5)s::competition_period_status,
  NULL,
  %(p3)s,
  %(p4)s,
  CURRENT_TIMESTAMP,
  CURRENT_TIMESTAMP
FROM users AS teacher
WHERE
  teacher.firebase_uid = %(p6)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
  AND LENGTH(BTRIM(%(p2)s)) BETWEEN 3 AND 80
  AND %(p3)s < %(p4)s
  AND %(p5)s::competition_period_status IN ('DRAFT', 'SCHEDULED')
  AND NOT EXISTS (
    SELECT 1
    FROM competition_periods AS existing
    WHERE
      existing.status <> 'CLOSED'
      AND existing.scope = 'REGULAR'
      AND existing.starts_at < %(p4)s
      AND existing.ends_at > %(p3)s
  )
RETURNING
  id,
  name,
  status::text AS "status",
  starts_at AS "startsAt",
  ends_at AS "endsAt",
  paused_at AS "pausedAt",
  closed_at AS "closedAt",
  created_at AS "createdAt",
  updated_at AS "updatedAt"
    
"""

# UpdateTeacherCompetitionPeriod.updatedPeriod — params: [$periodId, $name, $startsAt, $endsAt, $actorUid]
UPDATE_TEACHER_COMPETITION_PERIOD_UPDATED_PERIOD = """
UPDATE competition_periods AS period
SET
  name = BTRIM(%(p2)s),
  starts_at = %(p3)s,
  ends_at = %(p4)s,
  schedule = NULL,
  updated_at = CURRENT_TIMESTAMP
WHERE
  period.id = %(p1)s::uuid
  AND period.status <> 'CLOSED'
  AND LENGTH(BTRIM(%(p2)s)) BETWEEN 3 AND 80
  AND %(p3)s < %(p4)s
  AND EXISTS (
    SELECT 1
    FROM users AS teacher
    WHERE
      teacher.firebase_uid = %(p5)s
      AND teacher.role = 'TEACHER'
      AND teacher.profile_completed = TRUE
  )
  AND NOT EXISTS (
    SELECT 1
    FROM competition_periods AS existing
    WHERE
      existing.id <> period.id
      AND existing.status <> 'CLOSED'
      AND existing.scope = period.scope
      AND period.scope = 'REGULAR'
      AND existing.starts_at < %(p4)s
      AND existing.ends_at > %(p3)s
  )
  AND (
    period.status <> 'ACTIVE'
    OR (%(p3)s <= CURRENT_TIMESTAMP AND CURRENT_TIMESTAMP < %(p4)s)
  )
  AND (
    period.status <> 'SCHEDULED'
    OR CURRENT_TIMESTAMP < %(p4)s
  )
RETURNING
  id,
  name,
  status::text AS "status",
  starts_at AS "startsAt",
  ends_at AS "endsAt",
  paused_at AS "pausedAt",
  closed_at AS "closedAt",
  created_at AS "createdAt",
  updated_at AS "updatedAt"
    
"""

# SetTeacherCompetitionPeriodStatus.updatedPeriod — params: [$periodId, $status, $actorUid]
SET_TEACHER_COMPETITION_PERIOD_STATUS_UPDATED_PERIOD = """
UPDATE competition_periods AS period
SET
  status = %(p2)s::competition_period_status,
  active_slot = CASE
    WHEN %(p2)s::competition_period_status = 'ACTIVE'
      AND period.scope = 'REGULAR' THEN 'ACTIVE'
    ELSE NULL
  END,
  paused_at = CASE
    WHEN %(p2)s::competition_period_status = 'PAUSED' THEN CURRENT_TIMESTAMP
    WHEN %(p2)s::competition_period_status = 'ACTIVE' THEN NULL
    ELSE period.paused_at
  END,
  closed_at = CASE
    WHEN %(p2)s::competition_period_status = 'CLOSED' THEN CURRENT_TIMESTAMP
    ELSE period.closed_at
  END,
  updated_at = CURRENT_TIMESTAMP
WHERE
  period.id = %(p1)s::uuid
  AND period.status <> 'CLOSED'
  AND EXISTS (
    SELECT 1
    FROM users AS teacher
    WHERE
      teacher.firebase_uid = %(p3)s
      AND teacher.role = 'TEACHER'
      AND teacher.profile_completed = TRUE
  )
  AND (
    (period.status = 'DRAFT' AND %(p2)s::competition_period_status IN ('SCHEDULED', 'ACTIVE', 'CLOSED'))
    OR (period.status = 'SCHEDULED' AND %(p2)s::competition_period_status IN ('DRAFT', 'ACTIVE', 'PAUSED', 'CLOSED'))
    OR (period.status = 'ACTIVE' AND %(p2)s::competition_period_status IN ('PAUSED', 'CLOSED'))
    OR (period.status = 'PAUSED' AND %(p2)s::competition_period_status IN ('ACTIVE', 'CLOSED'))
  )
  AND (%(p2)s::competition_period_status <> 'SCHEDULED' OR CURRENT_TIMESTAMP < period.ends_at)
  AND (
    %(p2)s::competition_period_status <> 'ACTIVE'
    OR (
      period.starts_at <= CURRENT_TIMESTAMP
      AND CURRENT_TIMESTAMP < period.ends_at
      AND NOT EXISTS (
        SELECT 1
        FROM competition_periods AS active_period
        WHERE active_period.id <> period.id AND active_period.status = 'ACTIVE'
          AND active_period.scope = 'REGULAR' AND period.scope = 'REGULAR'
      )
    )
  )
RETURNING
  id,
  name,
  status::text AS "status",
  starts_at AS "startsAt",
  ends_at AS "endsAt",
  paused_at AS "pausedAt",
  closed_at AS "closedAt",
  created_at AS "createdAt",
  updated_at AS "updatedAt"
    
"""

# SetTeacherCompetitionPeriodStatus.compensatedUsers — params: [$periodId, $status, $actorUid]
SET_TEACHER_COMPETITION_PERIOD_STATUS_COMPENSATED_USERS = """
WITH period_points AS (
  SELECT
    transaction.user_uid,
    SUM(transaction.amount)::integer AS earned_points
  FROM capi_coin_transactions AS transaction
  WHERE
    transaction.competition_period_id = %(p1)s::uuid
    AND transaction.is_test = FALSE
    AND transaction.amount > 0
  GROUP BY transaction.user_uid
), adjustments AS (
  INSERT INTO capi_coin_transactions (
    user_uid, amount, base_amount, streak_multiplier_percent,
    streak_bonus, transaction_type, reason, source_id, class_group,
    competition_period_id, competition_week, is_test, created_at
  )
  SELECT
    student.firebase_uid,
    -LEAST(student.capi_coins, points.earned_points),
    -LEAST(student.capi_coins, points.earned_points),
    100,
    0,
    'PERIOD_CLOSE_ADJUSTMENT'::capi_coin_transaction_type,
    'Compensação de encerramento do período',
    CONCAT('period-close:', period.id::text),
    student.class_group,
    period.id,
    (
      (CURRENT_TIMESTAMP AT TIME ZONE 'America/Fortaleza')::date
      - (EXTRACT(ISODOW FROM CURRENT_TIMESTAMP AT TIME ZONE 'America/Fortaleza')::integer - 1)
    )::date,
    FALSE,
    CURRENT_TIMESTAMP
  FROM period_points AS points
  INNER JOIN users AS student
    ON student.firebase_uid = points.user_uid
  INNER JOIN competition_periods AS period
    ON period.id = %(p1)s::uuid
  WHERE
    %(p2)s::competition_period_status = 'CLOSED'
    AND period.status = 'CLOSED'
    AND student.capi_coins > 0
    AND EXISTS (
      SELECT 1 FROM users AS teacher
      WHERE teacher.firebase_uid = %(p3)s
        AND teacher.role = 'TEACHER'
        AND teacher.profile_completed = TRUE
    )
    AND NOT EXISTS (
      SELECT 1
      FROM capi_coin_transactions AS existing
      WHERE
        existing.user_uid = student.firebase_uid
        AND existing.competition_period_id = period.id
        AND existing.transaction_type = 'PERIOD_CLOSE_ADJUSTMENT'
    )
  RETURNING user_uid, amount
)
UPDATE users AS student
SET
  capi_coins = GREATEST(student.capi_coins + adjustment.amount, 0),
  updated_at = CURRENT_TIMESTAMP
FROM adjustments AS adjustment
WHERE student.firebase_uid = adjustment.user_uid
    
"""

# DeleteTeacherCompetitionPeriod.deletedPeriod — params: [$periodId, $actorUid]
DELETE_TEACHER_COMPETITION_PERIOD_DELETED_PERIOD = """
WITH authorized_period AS MATERIALIZED (
  SELECT period.*
  FROM competition_periods AS period
  WHERE
    period.id = %(p1)s::uuid
    AND period.status IN ('DRAFT', 'CLOSED')
    AND EXISTS (
      SELECT 1
      FROM users AS teacher
      WHERE
        teacher.firebase_uid = %(p2)s
        AND teacher.role = 'TEACHER'
        AND teacher.profile_completed = TRUE
    )
), target_attempts AS MATERIALIZED (
  SELECT DISTINCT transaction.attempt_id
  FROM capi_coin_transactions AS transaction
  INNER JOIN authorized_period AS period
    ON period.id = transaction.competition_period_id
  WHERE transaction.attempt_id IS NOT NULL
), deleted_transactions AS (
  DELETE FROM capi_coin_transactions AS transaction
  USING authorized_period AS period
  WHERE transaction.competition_period_id = period.id
  RETURNING transaction.attempt_id
), deleted_attempts AS (
  DELETE FROM activity_attempts AS attempt
  WHERE
    attempt.id IN (SELECT attempt_id FROM target_attempts)
    AND (SELECT COUNT(*) FROM deleted_transactions) >= 0
  RETURNING attempt.activity_session_id
), deleted_sessions AS (
  DELETE FROM activity_sessions AS session
  WHERE
    session.id IN (
      SELECT activity_session_id
      FROM deleted_attempts
      WHERE activity_session_id IS NOT NULL
    )
  RETURNING session.id
), deleted_memberships AS (
  DELETE FROM workshop_memberships AS membership
  USING workshop_events AS event, authorized_period AS period
  WHERE
    membership.event_id = event.id
    AND event.competition_period_id = period.id
  RETURNING membership.event_id
), deleted_teams AS (
  DELETE FROM workshop_teams AS team
  USING workshop_events AS event, authorized_period AS period
  WHERE
    team.event_id = event.id
    AND event.competition_period_id = period.id
    AND (SELECT COUNT(*) FROM deleted_memberships) >= 0
  RETURNING team.event_id
), deleted_events AS (
  DELETE FROM workshop_events AS event
  USING authorized_period AS period
  WHERE
    event.competition_period_id = period.id
    AND (SELECT COUNT(*) FROM deleted_teams) >= 0
  RETURNING event.competition_period_id
)
DELETE FROM competition_periods AS period
USING authorized_period AS authorized
WHERE
  period.id = authorized.id
  AND (SELECT COUNT(*) FROM deleted_sessions) >= 0
  AND (SELECT COUNT(*) FROM deleted_events) >= 0
RETURNING
  period.id,
  period.name,
  period.status::text AS "status",
  period.starts_at AS "startsAt",
  period.ends_at AS "endsAt",
  period.paused_at AS "pausedAt",
  period.closed_at AS "closedAt",
  period.created_at AS "createdAt",
  period.updated_at AS "updatedAt"
    
"""

# ActivateTeacherTestRun.affectedRows — params: [$testRunId, $durationMinutes, $actorUid]
ACTIVATE_TEACHER_TEST_RUN_AFFECTED_ROWS = """
WITH expired AS (
  UPDATE test_runs
  SET
    status = 'EXPIRED',
    active_slot = NULL,
    ended_at = COALESCE(ended_at, ends_at),
    updated_at = CURRENT_TIMESTAMP
  WHERE status = 'ACTIVE' AND ends_at <= CURRENT_TIMESTAMP
),
authorized_teacher AS (
  SELECT teacher.firebase_uid
  FROM users AS teacher
  WHERE
    teacher.firebase_uid = %(p3)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  LIMIT 1
),
created AS (
  INSERT INTO test_runs (
    id, created_by_uid, status, active_slot, duration_minutes,
    starts_at, ends_at, created_at, updated_at
  )
  SELECT
    %(p1)s::uuid,
    teacher.firebase_uid,
    'ACTIVE',
    'ACTIVE',
    %(p2)s,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP + (%(p2)s * INTERVAL '1 minute'),
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
  FROM authorized_teacher AS teacher
  WHERE %(p2)s BETWEEN 5 AND 120
  ON CONFLICT (active_slot) DO NOTHING
  RETURNING id, created_by_uid, duration_minutes, ends_at
)
INSERT INTO test_run_audit (
  test_run_id, actor_uid, action, details, created_at
)
SELECT
  created.id,
  created.created_by_uid,
  'ACTIVATED',
  jsonb_build_object(
    'durationMinutes', created.duration_minutes,
    'endsAt', created.ends_at,
    'accessPolicy', 'TEACHER_OWNER_ONLY'
  ),
  CURRENT_TIMESTAMP
FROM created
    
"""

# EndTeacherTestRun.affectedRows — params: [$testRunId, $actorUid]
END_TEACHER_TEST_RUN_AFFECTED_ROWS = """
WITH ended AS (
  UPDATE test_runs AS run
  SET
    status = 'ENDED',
    active_slot = NULL,
    ended_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  WHERE
    run.id = %(p1)s::uuid
    AND run.created_by_uid = %(p2)s
    AND run.status = 'ACTIVE'
    AND EXISTS (
      SELECT 1 FROM users AS teacher
      WHERE teacher.firebase_uid = %(p2)s
        AND teacher.role = 'TEACHER'
        AND teacher.profile_completed = TRUE
    )
  RETURNING id, created_by_uid
)
INSERT INTO test_run_audit (
  test_run_id, actor_uid, action, details, created_at
)
SELECT id, created_by_uid, 'ENDED', NULL, CURRENT_TIMESTAMP
FROM ended
    
"""

# CleanTeacherTestRun.affectedRows — params: [$testRunId, $actorUid]
CLEAN_TEACHER_TEST_RUN_AFFECTED_ROWS = """
WITH authorized_run AS (
  SELECT run.id, run.created_by_uid
  FROM test_runs AS run
  INNER JOIN users AS teacher
    ON teacher.firebase_uid = run.created_by_uid
  WHERE
    run.id = %(p1)s::uuid
    AND run.created_by_uid = %(p2)s
    AND run.status IN ('ENDED', 'EXPIRED')
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
),
deleted_attempts AS (
  DELETE FROM activity_attempts AS attempt
  USING authorized_run
  WHERE
    attempt.test_run_id = authorized_run.id
    AND attempt.is_test = TRUE
  RETURNING attempt.id
),
deleted_sessions AS (
  DELETE FROM activity_sessions AS session
  USING authorized_run
  WHERE
    session.test_run_id = authorized_run.id
    AND session.is_test = TRUE
  RETURNING session.id
),
cleaned AS (
  UPDATE test_runs AS run
  SET
    status = 'CLEANED',
    cleaned_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  FROM authorized_run
  WHERE run.id = authorized_run.id
  RETURNING run.id, run.created_by_uid
)
INSERT INTO test_run_audit (
  test_run_id, actor_uid, action, details, created_at
)
SELECT
  cleaned.id,
  cleaned.created_by_uid,
  'CLEANED',
  jsonb_build_object(
    'attemptsDeleted', (SELECT COUNT(*) FROM deleted_attempts),
    'sessionsDeleted', (SELECT COUNT(*) FROM deleted_sessions)
  ),
  CURRENT_TIMESTAMP
FROM cleaned
    
"""

# Nome da variável de cada $N, na ordem ($1, $2, ...). auth.uid é o usuário autenticado.
PARAMS = {
    'GET_TEACHER_TEST_RUN_TEST_RUN': ['actorUid'],
    'GET_PEDAGOGICAL_BANK_STATUS_COUNTS': [],
    'CREATE_TEACHER_COMPETITION_PERIOD_CREATED_PERIOD': ['periodId', 'name', 'startsAt', 'endsAt', 'status', 'actorUid'],
    'UPDATE_TEACHER_COMPETITION_PERIOD_UPDATED_PERIOD': ['periodId', 'name', 'startsAt', 'endsAt', 'actorUid'],
    'SET_TEACHER_COMPETITION_PERIOD_STATUS_UPDATED_PERIOD': ['periodId', 'status', 'actorUid'],
    'SET_TEACHER_COMPETITION_PERIOD_STATUS_COMPENSATED_USERS': ['periodId', 'status', 'actorUid'],
    'DELETE_TEACHER_COMPETITION_PERIOD_DELETED_PERIOD': ['periodId', 'actorUid'],
    'ACTIVATE_TEACHER_TEST_RUN_AFFECTED_ROWS': ['testRunId', 'durationMinutes', 'actorUid'],
    'END_TEACHER_TEST_RUN_AFFECTED_ROWS': ['testRunId', 'actorUid'],
    'CLEAN_TEACHER_TEST_RUN_AFFECTED_ROWS': ['testRunId', 'actorUid'],
}
