"""SQL copiado sem alteração de dataconnect/connector (queries.gql e mutations.gql).

Motor de atividades, trilha e economia. Os parâmetros $N viraram %(pN)s e o % literal virou %%,
como pede o psycopg. Gerado por script; não editar à mão.
"""

# ListStudentSeenPedagogicalItemIds.seenItems — params: [$studentUid, $activityId]
LIST_STUDENT_SEEN_PEDAGOGICAL_ITEM_IDS_SEEN_ITEMS = """
SELECT DISTINCT item->>'itemId' AS "itemId"
FROM activity_sessions AS session
CROSS JOIN LATERAL jsonb_array_elements(
  COALESCE(
    session.answer_key->'items',
    session.answer_key->'answers',
    '[]'::jsonb
  )
) AS item
WHERE session.user_uid = %(p1)s
  AND session.activity_id = %(p2)s
  AND session.status = 'SUBMITTED'
  AND item ? 'itemId'
ORDER BY "itemId"
    
"""

# CreateTestActivitySession.affectedRows — params: [$sessionId $testRunId $actorUid $activityId $phaseNumber $variantId $contentVersion $publicPayload $answerKey $expiresAt]
CREATE_TEST_ACTIVITY_SESSION_AFFECTED_ROWS = """
WITH authorized_run AS (
  SELECT run.id, run.created_by_uid, run.ends_at
  FROM test_runs AS run
  INNER JOIN users AS teacher
    ON teacher.firebase_uid = run.created_by_uid
  WHERE
    run.id = %(p2)s::uuid
    AND run.created_by_uid = %(p3)s
    AND run.status = 'ACTIVE'
    AND run.starts_at <= CURRENT_TIMESTAMP
    AND run.ends_at > CURRENT_TIMESTAMP
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
),
created AS (
  INSERT INTO activity_sessions (
    id, user_uid, activity_id, phase_number, variant_id,
    content_version, public_payload, answer_key, status,
    is_test, test_run_id, expires_at, created_at, updated_at
  )
  SELECT
    %(p1)s::uuid,
    authorized_run.created_by_uid,
    %(p4)s,
    %(p5)s,
    %(p6)s,
    %(p7)s,
    %(p8)s::jsonb,
    %(p9)s::jsonb,
    'OPEN',
    TRUE,
    authorized_run.id,
    LEAST(%(p10)s, authorized_run.ends_at),
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
  FROM authorized_run
  WHERE %(p5)s BETWEEN 1 AND 4
  ON CONFLICT (id) DO NOTHING
  RETURNING id, user_uid, test_run_id, activity_id, phase_number
)
INSERT INTO test_run_audit (
  test_run_id, actor_uid, action, details, created_at
)
SELECT
  created.test_run_id,
  created.user_uid,
  'SESSION_STARTED',
  jsonb_build_object(
    'sessionId', created.id,
    'activityId', created.activity_id,
    'phaseNumber', created.phase_number
  ),
  CURRENT_TIMESTAMP
FROM created
    
"""

# UpdateAuthoritativeActivitySessionState.affectedRows — params: [$sessionId, $studentUid, $answerKey, $publicPayload]
UPDATE_AUTHORITATIVE_ACTIVITY_SESSION_STATE_AFFECTED_ROWS = """
UPDATE activity_sessions
SET
  answer_key = %(p3)s::jsonb,
  public_payload = %(p4)s::jsonb,
  updated_at = CURRENT_TIMESTAMP
WHERE id = %(p1)s::uuid
  AND user_uid = %(p2)s
  AND status = 'OPEN'
    
"""

# MarkAuthoritativeActivitySessionSubmitted.affectedRows — params: [$sessionId, $studentUid]
MARK_AUTHORITATIVE_ACTIVITY_SESSION_SUBMITTED_AFFECTED_ROWS = """
UPDATE activity_sessions
SET
  status = 'SUBMITTED',
  submitted_at = COALESCE(submitted_at, CURRENT_TIMESTAMP),
  updated_at = CURRENT_TIMESTAMP
WHERE
  id = %(p1)s::uuid
  AND user_uid = %(p2)s
  AND status = 'OPEN'
    
"""

# RecordTestActivityAttempt.affectedRows — params: [$attemptId $sessionId $testRunId $actorUid $activityId $phaseNumber $score $correctAnswers $wrongAnswers $passed]
RECORD_TEST_ACTIVITY_ATTEMPT_AFFECTED_ROWS = """
WITH authorized_session AS (
  SELECT session.id, session.user_uid, session.test_run_id
  FROM activity_sessions AS session
  INNER JOIN test_runs AS run ON run.id = session.test_run_id
  INNER JOIN users AS teacher ON teacher.firebase_uid = run.created_by_uid
  WHERE
    session.id = %(p2)s::uuid
    AND session.test_run_id = %(p3)s::uuid
    AND session.user_uid = %(p4)s
    AND session.activity_id = %(p5)s
    AND session.phase_number = %(p6)s
    AND session.status = 'OPEN'
    AND session.is_test = TRUE
    AND session.expires_at > CURRENT_TIMESTAMP
    AND run.status = 'ACTIVE'
    AND run.ends_at > CURRENT_TIMESTAMP
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
),
created AS (
  INSERT INTO activity_attempts (
    id, user_uid, activity_id, activity_session_id, phase_number,
    score, correct_answers, wrong_answers, passed, first_completion,
    reward_base, streak_multiplier_percent, streak_bonus, reward_amount,
    reward_limit_reached, reward_suppression_reason, is_test, test_run_id,
    created_at
  )
  SELECT
    %(p1)s::uuid,
    authorized_session.user_uid,
    %(p5)s,
    authorized_session.id,
    %(p6)s,
    %(p7)s,
    %(p8)s,
    %(p9)s,
    %(p10)s,
    FALSE,
    0,
    100,
    0,
    0,
    FALSE,
    'NONE',
    TRUE,
    authorized_session.test_run_id,
    CURRENT_TIMESTAMP
  FROM authorized_session
  ON CONFLICT (id) DO NOTHING
  RETURNING id, user_uid, test_run_id, score, passed
),
submitted AS (
  UPDATE activity_sessions AS session
  SET
    status = 'SUBMITTED',
    submitted_at = CURRENT_TIMESTAMP,
    updated_at = CURRENT_TIMESTAMP
  FROM created
  WHERE session.id = created.id
  RETURNING created.id, created.user_uid, created.test_run_id,
    created.score, created.passed
)
INSERT INTO test_run_audit (
  test_run_id, actor_uid, action, details, created_at
)
SELECT
  submitted.test_run_id,
  submitted.user_uid,
  'SUBMITTED',
  jsonb_build_object(
    'sessionId', submitted.id,
    'score', submitted.score,
    'passed', submitted.passed
  ),
  CURRENT_TIMESTAMP
FROM submitted
    
"""

# RegisterMyCurrentPhaseAttempt.affectedRows — params: [$attemptId $sessionId $activityId $phaseNumber $score $correctAnswers $wrongAnswers $studentUid]
REGISTER_MY_CURRENT_PHASE_ATTEMPT_AFFECTED_ROWS = """
WITH eligible_attempt AS (
  SELECT
    sp.user_uid,
    sp.phase_number
  FROM student_progress AS sp
  INNER JOIN users AS u
    ON u.firebase_uid = sp.user_uid
  WHERE
    sp.user_uid = %(p8)s
    AND sp.phase_number = %(p4)s
    AND EXISTS (
      SELECT 1
      FROM activity_sessions AS session
      WHERE
        session.id = %(p2)s::uuid
        AND session.user_uid = %(p8)s
        AND session.activity_id = %(p3)s
        AND session.phase_number = %(p4)s
        AND session.status = 'OPEN'
    )
    AND (
      (
        sp.status = 'IN_PROGRESS'
        AND u.current_phase = %(p4)s
      )
      OR (
        sp.status = 'COMPLETED'
        AND %(p4)s <= u.current_phase
      )
    )
    AND %(p4)s BETWEEN 1 AND 4
    AND %(p5)s BETWEEN 0 AND 59
    AND %(p6)s >= 0
    AND %(p7)s >= 0
    AND LENGTH(%(p3)s) BETWEEN 1 AND 128
),
created_attempt AS (
  INSERT INTO activity_attempts (
    id,
    user_uid,
    activity_id,
    activity_session_id,
    phase_number,
    score,
    correct_answers,
    wrong_answers,
    passed,
    first_completion,
    reward_base,
    streak_multiplier_percent,
    streak_bonus,
    reward_amount,
    reward_limit_reached,
    created_at
  )
  SELECT
    %(p1)s::uuid,
    eligible_attempt.user_uid,
    %(p3)s,
    %(p2)s::uuid,
    %(p4)s,
    %(p5)s,
    %(p6)s,
    %(p7)s,
    FALSE,
    FALSE,
    0,
    100,
    0,
    0,
    FALSE,
    CURRENT_TIMESTAMP
  FROM eligible_attempt
  ON CONFLICT (id) DO NOTHING
  RETURNING user_uid, phase_number
)
UPDATE student_progress AS sp
SET
  score = GREATEST(sp.score, %(p5)s),
  attempts = sp.attempts + 1,
  correct_answers = GREATEST(sp.correct_answers, %(p6)s),
  wrong_answers = sp.wrong_answers + %(p7)s,
  updated_at = CURRENT_TIMESTAMP
FROM created_attempt
WHERE
  sp.user_uid = created_attempt.user_uid
  AND sp.phase_number = created_attempt.phase_number
    
"""

# CompleteMyCurrentPhase.affectedRows — params: [$attemptId $sessionId $activityId $phaseNumber $score $correctAnswers $wrongAnswers $studentUid]
COMPLETE_MY_CURRENT_PHASE_AFFECTED_ROWS = """
WITH settings AS (
  SELECT
    COALESCE((
      SELECT first_activity_reward
      FROM economy_config
      WHERE config_key = 'default'
    ), 100)::integer AS first_reward,
    COALESCE((
      SELECT repeat_activity_reward
      FROM economy_config
      WHERE config_key = 'default'
    ), 20)::integer AS repeat_reward,
    (
      SELECT rewarded_repeat_limit_per_day
      FROM economy_config
      WHERE config_key = 'default'
    )::integer AS repeat_limit,
    COALESCE((
      SELECT minimum_rewarded_attempt_interval_seconds
      FROM economy_config
      WHERE config_key = 'default'
    ), 30)::integer AS minimum_reward_interval_seconds,
    COALESCE((
      SELECT streak_tier_3_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 110)::integer AS tier_3,
    COALESCE((
      SELECT streak_tier_5_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 120)::integer AS tier_5,
    COALESCE((
      SELECT streak_tier_7_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 130)::integer AS tier_7
),
local_clock AS (
  SELECT
    (CURRENT_TIMESTAMP AT TIME ZONE 'America/Fortaleza')::date
      AS local_date
),
active_competition AS (
  SELECT period.id
  FROM competition_periods AS period
  WHERE
    period.scope = 'REGULAR'
    AND period.status IN ('SCHEDULED', 'ACTIVE')
    AND period.starts_at <= CURRENT_TIMESTAMP
    AND period.ends_at > CURRENT_TIMESTAMP
  ORDER BY period.starts_at DESC
  LIMIT 1
),
eligible_attempt AS (
  SELECT
    %(p1)s::uuid AS attempt_id,
    %(p2)s::uuid AS activity_session_id,
    %(p3)s AS activity_id,
    u.firebase_uid,
    u.class_group,
    u.current_phase,
    u.current_streak,
    u.last_streak_date,
    sp.status,
    (sp.status = 'IN_PROGRESS') AS first_completion,
    settings.*,
    local_clock.local_date,
    (
      SELECT COUNT(*)::integer
      FROM activity_attempts AS previous
      WHERE
        previous.user_uid = u.firebase_uid
        AND previous.passed = TRUE
        AND previous.first_completion = FALSE
        AND previous.reward_amount > 0
        AND (
          previous.created_at
          AT TIME ZONE 'America/Fortaleza'
        )::date = local_clock.local_date
    ) AS rewarded_repeats_today,
    (
      SELECT MAX(previous.created_at)
      FROM activity_attempts AS previous
      WHERE
        previous.user_uid = u.firebase_uid
        AND previous.passed = TRUE
        AND previous.reward_amount > 0
    ) AS last_rewarded_attempt_at
  FROM users AS u
  INNER JOIN student_progress AS sp
    ON sp.user_uid = u.firebase_uid
    AND sp.phase_number = %(p4)s
  CROSS JOIN settings
  CROSS JOIN local_clock
  WHERE
    u.firebase_uid = %(p8)s
    AND EXISTS (
      SELECT 1
      FROM activity_sessions AS session
      WHERE
        session.id = %(p2)s::uuid
        AND session.user_uid = %(p8)s
        AND session.activity_id = %(p3)s
        AND session.phase_number = %(p4)s
        AND session.status = 'OPEN'
    )
    AND (
      (
        sp.status = 'IN_PROGRESS'
        AND u.current_phase = %(p4)s
      )
      OR (
        sp.status = 'COMPLETED'
        AND %(p4)s <= u.current_phase
      )
    )
    AND %(p4)s BETWEEN 1 AND 4
    AND %(p5)s BETWEEN 60 AND 100
    AND %(p6)s >= 1
    AND %(p7)s >= 0
    AND LENGTH(%(p3)s) BETWEEN 1 AND 128
),
reward_policy AS (
  SELECT
    eligible_attempt.*,
    (
      NOT first_completion
      AND repeat_limit IS NOT NULL
      AND rewarded_repeats_today >= repeat_limit
    ) AS reward_limit_reached,
    CASE
      WHEN NOT first_completion
        AND last_rewarded_attempt_at IS NOT NULL
        AND last_rewarded_attempt_at > (
          CURRENT_TIMESTAMP
          - minimum_reward_interval_seconds * INTERVAL '1 second'
        ) THEN 'RATE_LIMIT'
      WHEN NOT first_completion
        AND repeat_limit IS NOT NULL
        AND rewarded_repeats_today >= repeat_limit
        THEN 'DAILY_LIMIT'
      ELSE 'NONE'
    END::reward_suppression_reason AS reward_suppression_reason,
    CASE
      WHEN first_completion THEN first_reward
      WHEN last_rewarded_attempt_at IS NOT NULL
        AND last_rewarded_attempt_at > (
          CURRENT_TIMESTAMP
          - minimum_reward_interval_seconds * INTERVAL '1 second'
        ) THEN 0
      WHEN repeat_limit IS NULL
        OR rewarded_repeats_today < repeat_limit
        THEN repeat_reward
      ELSE 0
    END AS reward_base
  FROM eligible_attempt
),
streak_seed AS (
  SELECT
    reward_policy.*,
    CASE
      WHEN reward_base <= 0 THEN current_streak
      WHEN last_streak_date = local_date
        THEN GREATEST(current_streak, 1)
      WHEN last_streak_date = local_date - 1
        THEN current_streak + 1
      ELSE 1
    END AS next_streak
  FROM reward_policy
),
reward_context AS (
  SELECT
    streak_seed.*,
    100 AS multiplier_percent
  FROM streak_seed
),
reward_values AS (
  SELECT
    reward_context.*,
    FLOOR(
      reward_base * multiplier_percent / 100.0
    )::integer AS reward_amount
  FROM reward_context
),
created_attempt AS (
  INSERT INTO activity_attempts (
    id,
    user_uid,
    activity_id,
    activity_session_id,
    phase_number,
    score,
    correct_answers,
    wrong_answers,
    passed,
    first_completion,
    reward_base,
    streak_multiplier_percent,
    streak_bonus,
    reward_amount,
    reward_limit_reached,
    reward_suppression_reason,
    created_at
  )
  SELECT
    attempt_id,
    firebase_uid,
    activity_id,
    activity_session_id,
    %(p4)s,
    %(p5)s,
    %(p6)s,
    %(p7)s,
    TRUE,
    first_completion,
    reward_base,
    multiplier_percent,
    reward_amount - reward_base,
    reward_amount,
    reward_limit_reached,
    reward_suppression_reason,
    CURRENT_TIMESTAMP
  FROM reward_values
  ON CONFLICT (id) DO NOTHING
  RETURNING id, user_uid, phase_number
),
updated_progress AS (
  UPDATE student_progress AS sp
  SET
    status = 'COMPLETED',
    score = GREATEST(sp.score, %(p5)s),
    attempts = sp.attempts + 1,
    correct_answers = GREATEST(sp.correct_answers, %(p6)s),
    wrong_answers = sp.wrong_answers + %(p7)s,
    completed_at = COALESCE(sp.completed_at, CURRENT_TIMESTAMP),
    updated_at = CURRENT_TIMESTAMP
  FROM created_attempt
  WHERE
    sp.user_uid = created_attempt.user_uid
    AND sp.phase_number = created_attempt.phase_number
  RETURNING sp.user_uid
),
rewarded_user AS (
  UPDATE users AS u
  SET
    current_phase = CASE
      WHEN values.first_completion
        THEN LEAST(u.current_phase + 1, 4)
      ELSE u.current_phase
    END,
    capi_coins = u.capi_coins + values.reward_amount,
    current_streak = CASE
      WHEN values.reward_amount > 0 THEN values.next_streak
      ELSE u.current_streak
    END,
    last_streak_date = CASE
      WHEN values.reward_amount > 0 THEN values.local_date
      ELSE u.last_streak_date
    END,
    updated_at = CURRENT_TIMESTAMP
  FROM created_attempt
  INNER JOIN reward_values AS values
    ON values.attempt_id = created_attempt.id
  WHERE u.firebase_uid = created_attempt.user_uid
  RETURNING
    u.firebase_uid,
    created_attempt.id AS attempt_id,
    values.activity_id,
    values.first_completion,
    values.reward_base,
    values.multiplier_percent,
    values.reward_amount,
    values.class_group,
    values.local_date
)
INSERT INTO capi_coin_transactions (
  user_uid,
  attempt_id,
  amount,
  base_amount,
  streak_multiplier_percent,
  streak_bonus,
  transaction_type,
  reason,
  source_id,
  phase_number,
  class_group,
  competition_period_id,
  competition_week,
  created_at
)
SELECT
  rewarded_user.firebase_uid,
  rewarded_user.attempt_id,
  rewarded_user.reward_amount,
  rewarded_user.reward_base,
  rewarded_user.multiplier_percent,
  rewarded_user.reward_amount - rewarded_user.reward_base,
  CASE
    WHEN rewarded_user.first_completion THEN 'ACTIVITY_REWARD'
    ELSE 'ACTIVITY_REPEAT_REWARD'
  END::capi_coin_transaction_type,
  CASE
    WHEN rewarded_user.first_completion
      THEN CONCAT('Atividade da Fase ', %(p4)s::text)
    ELSE CONCAT('Revisão da atividade da Fase ', %(p4)s::text)
  END,
  %(p3)s,
  %(p4)s,
  rewarded_user.class_group,
  (SELECT id FROM active_competition),
  (
    rewarded_user.local_date
    - (
      EXTRACT(ISODOW FROM rewarded_user.local_date)::integer - 1
    )
  )::date,
  CURRENT_TIMESTAMP
FROM rewarded_user
WHERE rewarded_user.reward_amount > 0
    
"""

# RecordWorkshopActivityAttempt.affectedRows — params: [$attemptId $sessionId $studentUid $activityId $phaseNumber $score $correctAnswers $wrongAnswers]
RECORD_WORKSHOP_ACTIVITY_ATTEMPT_AFFECTED_ROWS = """
WITH eligible AS (
  SELECT
    session.id AS session_id,
    event.competition_period_id,
    users.class_group
  FROM activity_sessions AS session
  INNER JOIN users ON users.firebase_uid = session.user_uid
  INNER JOIN workshop_memberships AS membership
    ON membership.user_uid = session.user_uid
  INNER JOIN workshop_events AS event
    ON event.id = membership.event_id
  INNER JOIN competition_periods AS period
    ON period.id = event.competition_period_id
  WHERE session.id = %(p2)s::uuid
    AND session.user_uid = %(p3)s
    AND session.activity_id = %(p4)s
    AND session.phase_number = %(p5)s
    AND session.status = 'OPEN'
    AND session.is_test = FALSE
    AND event.status = 'ACTIVE'
    AND period.status IN ('SCHEDULED', 'ACTIVE')
    AND period.starts_at <= CURRENT_TIMESTAMP
    AND period.ends_at > CURRENT_TIMESTAMP
    AND session.expires_at > CURRENT_TIMESTAMP
  LIMIT 1
), inserted_attempt AS (
  INSERT INTO activity_attempts (
    id,
    user_uid,
    activity_id,
    activity_session_id,
    phase_number,
    score,
    correct_answers,
    wrong_answers,
    passed,
    first_completion,
    reward_base,
    streak_multiplier_percent,
    streak_bonus,
    reward_amount,
    reward_limit_reached,
    reward_suppression_reason,
    is_test,
    created_at
  )
  SELECT
    %(p1)s::uuid,
    %(p3)s,
    %(p4)s,
    eligible.session_id,
    %(p5)s,
    %(p6)s,
    %(p7)s,
    %(p8)s,
    TRUE,
    NOT EXISTS (
      SELECT 1 FROM activity_attempts AS previous
      WHERE previous.user_uid = %(p3)s
        AND previous.activity_id = %(p4)s
        AND previous.is_test = FALSE
    ),
    %(p6)s,
    100,
    0,
    %(p6)s,
    FALSE,
    'NONE',
    FALSE,
    CURRENT_TIMESTAMP
  FROM eligible
  ON CONFLICT (activity_session_id) DO NOTHING
  RETURNING id, user_uid, phase_number, reward_amount
), inserted_transaction AS (
  INSERT INTO capi_coin_transactions (
    user_uid,
    attempt_id,
    competition_period_id,
    amount,
    base_amount,
    streak_multiplier_percent,
    streak_bonus,
    transaction_type,
    reason,
    source_id,
    phase_number,
    class_group,
    competition_week,
    is_test,
    created_at
  )
  SELECT
    inserted_attempt.user_uid,
    inserted_attempt.id,
    eligible.competition_period_id,
    inserted_attempt.reward_amount,
    inserted_attempt.reward_amount,
    100,
    0,
    'ACTIVITY_REPEAT_REWARD',
    'Rodada concluída na oficina Ciência Delas',
    eligible.session_id::text,
    inserted_attempt.phase_number,
    eligible.class_group,
    date_trunc('week', CURRENT_TIMESTAMP)::date,
    FALSE,
    CURRENT_TIMESTAMP
  FROM inserted_attempt
  INNER JOIN eligible ON TRUE
  RETURNING user_uid, amount
), updated_user AS (
  UPDATE users
  SET
    capi_coins = capi_coins + inserted_transaction.amount,
    updated_at = CURRENT_TIMESTAMP
  FROM inserted_transaction
  WHERE users.firebase_uid = inserted_transaction.user_uid
  RETURNING users.firebase_uid
)
UPDATE activity_sessions
SET
  status = 'SUBMITTED',
  submitted_at = CURRENT_TIMESTAMP,
  updated_at = CURRENT_TIMESTAMP
FROM inserted_attempt
WHERE activity_sessions.id = %(p2)s::uuid
  AND inserted_attempt.id = %(p1)s::uuid
    
"""

# InitializeMyTrail.affectedRows — params: [{ _expr: "auth.uid" }]
INITIALIZE_MY_TRAIL_AFFECTED_ROWS = """
UPDATE users AS u
SET
  current_phase = 0,
  updated_at = CURRENT_TIMESTAMP
WHERE
  u.firebase_uid = %(p1)s
  AND u.current_phase = 1
  AND NOT EXISTS (
    SELECT 1
    FROM student_progress AS sp
    WHERE sp.user_uid = u.firebase_uid
  )
    
"""

# CompleteMyIntroduction.affectedRows — params: [{ _expr: "auth.uid" }]
COMPLETE_MY_INTRODUCTION_AFFECTED_ROWS = """
WITH settings AS (
  SELECT
    COALESCE((
      SELECT first_content_reward
      FROM economy_config
      WHERE config_key = 'default'
    ), 20)::integer AS base_reward,
    COALESCE((
      SELECT streak_tier_3_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 110)::integer AS tier_3,
    COALESCE((
      SELECT streak_tier_5_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 120)::integer AS tier_5,
    COALESCE((
      SELECT streak_tier_7_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 130)::integer AS tier_7
),
local_clock AS (
  SELECT
    (CURRENT_TIMESTAMP AT TIME ZONE 'America/Fortaleza')::date
      AS local_date
),
active_competition AS (
  SELECT period.id
  FROM competition_periods AS period
  WHERE
    period.scope = 'REGULAR'
    AND period.status IN ('SCHEDULED', 'ACTIVE')
    AND period.starts_at <= CURRENT_TIMESTAMP
    AND period.ends_at > CURRENT_TIMESTAMP
  ORDER BY period.starts_at DESC
  LIMIT 1
),
completed_progress AS (
  INSERT INTO student_progress (
    user_uid,
    phase_number,
    status,
    score,
    attempts,
    correct_answers,
    wrong_answers,
    started_at,
    completed_at,
    updated_at
  )
  SELECT
    u.firebase_uid,
    0,
    'COMPLETED',
    100,
    1,
    1,
    0,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
  FROM users AS u
  WHERE
    u.firebase_uid = %(p1)s
    AND u.current_phase = 0
  ON CONFLICT (user_uid, phase_number) DO NOTHING
  RETURNING user_uid
),
reward_seed AS (
  SELECT
    u.firebase_uid,
    u.class_group,
    settings.base_reward,
    settings.tier_3,
    settings.tier_5,
    settings.tier_7,
    local_clock.local_date,
    CASE
      WHEN u.last_streak_date = local_clock.local_date
        THEN GREATEST(u.current_streak, 1)
      WHEN u.last_streak_date = local_clock.local_date - 1
        THEN u.current_streak + 1
      ELSE 1
    END AS next_streak
  FROM users AS u
  INNER JOIN completed_progress AS progress
    ON progress.user_uid = u.firebase_uid
  CROSS JOIN settings
  CROSS JOIN local_clock
),
reward_context AS (
  SELECT
    reward_seed.*,
    100 AS multiplier_percent
  FROM reward_seed
),
reward_values AS (
  SELECT
    reward_context.*,
    FLOOR(
      base_reward * multiplier_percent / 100.0
    )::integer AS reward_amount
  FROM reward_context
),
credited_user AS (
  UPDATE users AS u
  SET
    current_phase = 1,
    capi_coins = u.capi_coins + values.reward_amount,
    current_streak = values.next_streak,
    last_streak_date = values.local_date,
    updated_at = CURRENT_TIMESTAMP
  FROM reward_values AS values
  WHERE u.firebase_uid = values.firebase_uid
  RETURNING
    u.firebase_uid,
    values.class_group,
    values.base_reward,
    values.multiplier_percent,
    values.reward_amount,
    values.local_date
)
INSERT INTO capi_coin_transactions (
  user_uid,
  amount,
  base_amount,
  streak_multiplier_percent,
  streak_bonus,
  transaction_type,
  reason,
  source_id,
  phase_number,
  class_group,
  competition_period_id,
  competition_week,
  created_at
)
SELECT
  credited_user.firebase_uid,
  credited_user.reward_amount,
  credited_user.base_reward,
  credited_user.multiplier_percent,
  credited_user.reward_amount - credited_user.base_reward,
  'CONTENT_REWARD',
  'Conclusão do Passo 0',
  'introduction-0',
  0,
  credited_user.class_group,
  (SELECT id FROM active_competition),
  (
    credited_user.local_date
    - (
      EXTRACT(ISODOW FROM credited_user.local_date)::integer - 1
    )
  )::date,
  CURRENT_TIMESTAMP
FROM credited_user
    
"""

# CompleteMyCurrentPhaseContent.affectedRows — params: [$phaseNumber, { _expr: "auth.uid" }]
COMPLETE_MY_CURRENT_PHASE_CONTENT_AFFECTED_ROWS = """
WITH settings AS (
  SELECT
    COALESCE((
      SELECT first_content_reward
      FROM economy_config
      WHERE config_key = 'default'
    ), 20)::integer AS base_reward,
    COALESCE((
      SELECT streak_tier_3_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 110)::integer AS tier_3,
    COALESCE((
      SELECT streak_tier_5_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 120)::integer AS tier_5,
    COALESCE((
      SELECT streak_tier_7_percent
      FROM economy_config
      WHERE config_key = 'default'
    ), 130)::integer AS tier_7
),
local_clock AS (
  SELECT
    (CURRENT_TIMESTAMP AT TIME ZONE 'America/Fortaleza')::date
      AS local_date
),
active_competition AS (
  SELECT period.id
  FROM competition_periods AS period
  WHERE
    period.scope = 'REGULAR'
    AND period.status IN ('SCHEDULED', 'ACTIVE')
    AND period.starts_at <= CURRENT_TIMESTAMP
    AND period.ends_at > CURRENT_TIMESTAMP
  ORDER BY period.starts_at DESC
  LIMIT 1
),
started_progress AS (
  INSERT INTO student_progress (
    user_uid,
    phase_number,
    status,
    score,
    attempts,
    correct_answers,
    wrong_answers,
    started_at,
    updated_at
  )
  SELECT
    u.firebase_uid,
    %(p1)s,
    'IN_PROGRESS',
    0,
    0,
    0,
    0,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
  FROM users AS u
  WHERE
    u.firebase_uid = %(p2)s
    AND u.current_phase = %(p1)s
    AND %(p1)s BETWEEN 1 AND 4
  ON CONFLICT (user_uid, phase_number) DO UPDATE
  SET
    status = 'IN_PROGRESS',
    started_at = COALESCE(
      student_progress.started_at,
      CURRENT_TIMESTAMP
    ),
    updated_at = CURRENT_TIMESTAMP
  WHERE student_progress.status = 'NOT_STARTED'
  RETURNING user_uid
),
reward_seed AS (
  SELECT
    u.firebase_uid,
    u.class_group,
    settings.base_reward,
    settings.tier_3,
    settings.tier_5,
    settings.tier_7,
    local_clock.local_date,
    CASE
      WHEN u.last_streak_date = local_clock.local_date
        THEN GREATEST(u.current_streak, 1)
      WHEN u.last_streak_date = local_clock.local_date - 1
        THEN u.current_streak + 1
      ELSE 1
    END AS next_streak
  FROM users AS u
  INNER JOIN started_progress AS progress
    ON progress.user_uid = u.firebase_uid
  CROSS JOIN settings
  CROSS JOIN local_clock
),
reward_context AS (
  SELECT
    reward_seed.*,
    100 AS multiplier_percent
  FROM reward_seed
),
reward_values AS (
  SELECT
    reward_context.*,
    FLOOR(
      base_reward * multiplier_percent / 100.0
    )::integer AS reward_amount
  FROM reward_context
),
credited_user AS (
  UPDATE users AS u
  SET
    capi_coins = u.capi_coins + values.reward_amount,
    current_streak = values.next_streak,
    last_streak_date = values.local_date,
    updated_at = CURRENT_TIMESTAMP
  FROM reward_values AS values
  WHERE u.firebase_uid = values.firebase_uid
  RETURNING
    u.firebase_uid,
    values.class_group,
    values.base_reward,
    values.multiplier_percent,
    values.reward_amount,
    values.local_date
)
INSERT INTO capi_coin_transactions (
  user_uid,
  amount,
  base_amount,
  streak_multiplier_percent,
  streak_bonus,
  transaction_type,
  reason,
  source_id,
  phase_number,
  class_group,
  competition_period_id,
  competition_week,
  created_at
)
SELECT
  credited_user.firebase_uid,
  credited_user.reward_amount,
  credited_user.base_reward,
  credited_user.multiplier_percent,
  credited_user.reward_amount - credited_user.base_reward,
  'CONTENT_REWARD',
  CONCAT('Conteúdo da Fase ', %(p1)s::text),
  CONCAT('phase-', %(p1)s::text, '-content'),
  %(p1)s,
  credited_user.class_group,
  (SELECT id FROM active_competition),
  (
    credited_user.local_date
    - (
      EXTRACT(ISODOW FROM credited_user.local_date)::integer - 1
    )
  )::date,
  CURRENT_TIMESTAMP
FROM credited_user
    
"""

# Nome da variável de cada $N, na ordem ($1, $2, ...). auth.uid é o usuário autenticado.
PARAMS = {
    'LIST_STUDENT_SEEN_PEDAGOGICAL_ITEM_IDS_SEEN_ITEMS': ['studentUid', 'activityId'],
    'CREATE_TEST_ACTIVITY_SESSION_AFFECTED_ROWS': ['sessionId', 'testRunId', 'actorUid', 'activityId', 'phaseNumber', 'variantId', 'contentVersion', 'publicPayload', 'answerKey', 'expiresAt'],
    'UPDATE_AUTHORITATIVE_ACTIVITY_SESSION_STATE_AFFECTED_ROWS': ['sessionId', 'studentUid', 'answerKey', 'publicPayload'],
    'MARK_AUTHORITATIVE_ACTIVITY_SESSION_SUBMITTED_AFFECTED_ROWS': ['sessionId', 'studentUid'],
    'RECORD_TEST_ACTIVITY_ATTEMPT_AFFECTED_ROWS': ['attemptId', 'sessionId', 'testRunId', 'actorUid', 'activityId', 'phaseNumber', 'score', 'correctAnswers', 'wrongAnswers', 'passed'],
    'REGISTER_MY_CURRENT_PHASE_ATTEMPT_AFFECTED_ROWS': ['attemptId', 'sessionId', 'activityId', 'phaseNumber', 'score', 'correctAnswers', 'wrongAnswers', 'studentUid'],
    'COMPLETE_MY_CURRENT_PHASE_AFFECTED_ROWS': ['attemptId', 'sessionId', 'activityId', 'phaseNumber', 'score', 'correctAnswers', 'wrongAnswers', 'studentUid'],
    'RECORD_WORKSHOP_ACTIVITY_ATTEMPT_AFFECTED_ROWS': ['attemptId', 'sessionId', 'studentUid', 'activityId', 'phaseNumber', 'score', 'correctAnswers', 'wrongAnswers'],
    'INITIALIZE_MY_TRAIL_AFFECTED_ROWS': ['auth.uid'],
    'COMPLETE_MY_INTRODUCTION_AFFECTED_ROWS': ['auth.uid'],
    'COMPLETE_MY_CURRENT_PHASE_CONTENT_AFFECTED_ROWS': ['phaseNumber', 'auth.uid'],
}
