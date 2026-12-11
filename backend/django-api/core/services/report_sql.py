"""SQL copiado sem alteração de dataconnect/connector/queries.gql.

Gerado a partir das operações GetGlobalRankings, GetTeacherDashboard e
GetPilotExportRows. Os parâmetros $N viraram %(pN)s; onde o SQL Connect
injetava auth.uid, a view passa o UID do usuário autenticado.
"""

# GetGlobalRankings.individualRanking — params: [{ _expr: "auth.uid" }, $studentLimit]
GET_GLOBAL_RANKINGS_INDIVIDUAL_RANKING = """
WITH authorized_viewer AS (
  SELECT 1
  FROM users AS viewer
  WHERE
    viewer.firebase_uid = %(p1)s
    AND viewer.profile_completed = TRUE
  LIMIT 1
),
student_totals AS (
  SELECT
    student.preferred_name,
    student.class_group,
    student.avatar_id,
    student.avatar_url,
    COALESCE(SUM(transactions.amount), 0)::integer AS total_points
  FROM users AS student
  CROSS JOIN authorized_viewer
  LEFT JOIN capi_coin_transactions AS transactions
    ON transactions.user_uid = student.firebase_uid
    AND transactions.amount > 0
    AND transactions.is_test = FALSE
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
  GROUP BY
    student.firebase_uid,
    student.preferred_name,
    student.class_group,
    student.avatar_id,
    student.avatar_url
),
ranked_students AS (
  SELECT
    DENSE_RANK() OVER (ORDER BY total_points DESC)::integer AS position,
    preferred_name,
    class_group,
    avatar_id,
    avatar_url,
    total_points
  FROM student_totals
)
SELECT
  position,
  preferred_name AS "preferredName",
  class_group::text AS "classGroup",
  avatar_id::text AS "avatarId",
  avatar_url AS "avatarUrl",
  total_points AS "totalPoints"
FROM ranked_students
ORDER BY position ASC, preferred_name ASC
LIMIT LEAST(GREATEST(%(p2)s, 1), 100)
    
"""

# GetGlobalRankings.classRanking — params: [{ _expr: "auth.uid" }]
GET_GLOBAL_RANKINGS_CLASS_RANKING = """
WITH authorized_viewer AS (
  SELECT 1
  FROM users AS viewer
  WHERE
    viewer.firebase_uid = %(p1)s
    AND viewer.profile_completed = TRUE
  LIMIT 1
),
student_totals AS (
  SELECT
    student.firebase_uid,
    student.class_group,
    COALESCE(SUM(transactions.amount), 0)::integer AS total_points
  FROM users AS student
  CROSS JOIN authorized_viewer
  LEFT JOIN capi_coin_transactions AS transactions
    ON transactions.user_uid = student.firebase_uid
    AND transactions.amount > 0
    AND transactions.is_test = FALSE
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
  GROUP BY student.firebase_uid, student.class_group
),
class_totals AS (
  SELECT
    class_group,
    COUNT(*)::integer AS registered_students,
    COUNT(*) FILTER (WHERE total_points > 0)::integer
      AS participating_students,
    COALESCE(SUM(total_points), 0)::integer AS total_points
  FROM student_totals
  GROUP BY class_group
),
ranked_classes AS (
  SELECT
    DENSE_RANK() OVER (ORDER BY total_points DESC)::integer AS position,
    class_group,
    registered_students,
    participating_students,
    total_points
  FROM class_totals
)
SELECT
  position,
  class_group::text AS "classGroup",
  registered_students AS "registeredStudents",
  participating_students AS "participatingStudents",
  total_points AS "totalPoints"
FROM ranked_classes
ORDER BY position ASC, class_group ASC
    
"""

# GetTeacherDashboard.summary — params: [$periodId, { _expr: "auth.uid" }]
GET_TEACHER_DASHBOARD_SUMMARY = """
WITH authorized_teacher AS (
  SELECT 1
  FROM users AS teacher
  WHERE
    teacher.firebase_uid = %(p2)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  LIMIT 1
),
target_period AS (
  SELECT period.id, period.starts_at, period.ends_at
  FROM competition_periods AS period
  CROSS JOIN authorized_teacher
  WHERE period.id = %(p1)s::uuid
),
students AS (
  SELECT student.firebase_uid
  FROM users AS student
  CROSS JOIN target_period
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
),
period_attempts AS (
  SELECT attempt.*
  FROM activity_attempts AS attempt
  INNER JOIN students ON students.firebase_uid = attempt.user_uid
  CROSS JOIN target_period AS period
  WHERE
    attempt.created_at >= period.starts_at
    AND attempt.created_at < period.ends_at
    AND attempt.is_test = FALSE
),
period_transactions AS (
  SELECT transaction.user_uid, transaction.amount
  FROM capi_coin_transactions AS transaction
  INNER JOIN students ON students.firebase_uid = transaction.user_uid
  CROSS JOIN target_period AS period
  WHERE
    transaction.competition_period_id = period.id
    AND transaction.amount > 0
    AND transaction.is_test = FALSE
),
participants AS (
  SELECT user_uid FROM period_attempts
  UNION
  SELECT user_uid FROM period_transactions
)
SELECT
  COUNT(DISTINCT students.firebase_uid)::integer AS "totalStudents",
  COUNT(DISTINCT participants.user_uid)::integer
    AS "participatingStudents",
  COALESCE((SELECT SUM(amount) FROM period_transactions), 0)::integer
    AS "totalPoints",
  (SELECT COUNT(*) FROM period_attempts)::integer AS "totalAttempts",
  (SELECT COUNT(*) FROM period_attempts WHERE passed = TRUE)::integer
    AS "approvedAttempts",
  COALESCE((SELECT ROUND(AVG(score)) FROM period_attempts), 0)::integer
    AS "averageScore",
  COUNT(DISTINCT students.firebase_uid) FILTER (
    WHERE EXISTS (
      SELECT 1
      FROM student_progress AS progress
      WHERE
        progress.user_uid = students.firebase_uid
        AND progress.phase_number = 4
        AND progress.status = 'COMPLETED'
    )
  )::integer AS "completedTrailStudents"
FROM students
LEFT JOIN participants
  ON participants.user_uid = students.firebase_uid
    
"""

# GetTeacherDashboard.classMetrics — params: [$periodId, { _expr: "auth.uid" }]
GET_TEACHER_DASHBOARD_CLASS_METRICS = """
WITH authorized_teacher AS (
  SELECT 1
  FROM users AS teacher
  WHERE
    teacher.firebase_uid = %(p2)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  LIMIT 1
),
target_period AS (
  SELECT period.id, period.starts_at, period.ends_at
  FROM competition_periods AS period
  CROSS JOIN authorized_teacher
  WHERE period.id = %(p1)s::uuid
),
students AS (
  SELECT student.firebase_uid, student.class_group
  FROM users AS student
  CROSS JOIN target_period
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
),
period_attempts AS (
  SELECT attempt.*
  FROM activity_attempts AS attempt
  INNER JOIN students ON students.firebase_uid = attempt.user_uid
  CROSS JOIN target_period AS period
  WHERE
    attempt.created_at >= period.starts_at
    AND attempt.created_at < period.ends_at
    AND attempt.is_test = FALSE
),
period_transactions AS (
  SELECT transaction.user_uid, transaction.amount
  FROM capi_coin_transactions AS transaction
  INNER JOIN students ON students.firebase_uid = transaction.user_uid
  CROSS JOIN target_period AS period
  WHERE
    transaction.competition_period_id = period.id
    AND transaction.amount > 0
    AND transaction.is_test = FALSE
),
participants AS (
  SELECT user_uid FROM period_attempts
  UNION
  SELECT user_uid FROM period_transactions
),
attempt_totals AS (
  SELECT
    user_uid,
    COUNT(*)::integer AS attempts,
    ROUND(AVG(score))::integer AS average_score
  FROM period_attempts
  GROUP BY user_uid
),
point_totals AS (
  SELECT user_uid, SUM(amount)::integer AS points
  FROM period_transactions
  GROUP BY user_uid
),
progress_totals AS (
  SELECT
    progress.user_uid,
    COUNT(*) FILTER (
      WHERE
        progress.phase_number BETWEEN 0 AND 4
        AND progress.status = 'COMPLETED'
    )::integer AS completed_steps
  FROM student_progress AS progress
  INNER JOIN students ON students.firebase_uid = progress.user_uid
  GROUP BY progress.user_uid
)
SELECT
  students.class_group::text AS "classGroup",
  COUNT(*)::integer AS "registeredStudents",
  COUNT(*) FILTER (
    WHERE participants.user_uid IS NOT NULL
  )::integer AS "participatingStudents",
  COALESCE(SUM(point_totals.points), 0)::integer AS "totalPoints",
  COALESCE(SUM(attempt_totals.attempts), 0)::integer
    AS "totalAttempts",
  COALESCE(ROUND(AVG(attempt_totals.average_score)), 0)::integer
    AS "averageScore",
  COALESCE(
    ROUND(AVG(COALESCE(progress_totals.completed_steps, 0)) * 20),
    0
  )::integer AS "progressPercent"
FROM students
LEFT JOIN participants
  ON participants.user_uid = students.firebase_uid
LEFT JOIN attempt_totals
  ON attempt_totals.user_uid = students.firebase_uid
LEFT JOIN point_totals
  ON point_totals.user_uid = students.firebase_uid
LEFT JOIN progress_totals
  ON progress_totals.user_uid = students.firebase_uid
GROUP BY students.class_group
ORDER BY students.class_group ASC
    
"""

# GetTeacherDashboard.phaseMetrics — params: [$periodId, { _expr: "auth.uid" }]
GET_TEACHER_DASHBOARD_PHASE_METRICS = """
WITH authorized_teacher AS (
  SELECT 1
  FROM users AS teacher
  WHERE
    teacher.firebase_uid = %(p2)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  LIMIT 1
),
target_period AS (
  SELECT period.starts_at, period.ends_at
  FROM competition_periods AS period
  CROSS JOIN authorized_teacher
  WHERE period.id = %(p1)s::uuid
),
students AS (
  SELECT student.firebase_uid
  FROM users AS student
  CROSS JOIN target_period
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
),
phases AS (
  SELECT GENERATE_SERIES(1, 4)::integer AS phase_number
),
attempts AS (
  SELECT attempt.*
  FROM activity_attempts AS attempt
  INNER JOIN students ON students.firebase_uid = attempt.user_uid
  CROSS JOIN target_period AS period
  WHERE
    attempt.created_at >= period.starts_at
    AND attempt.created_at < period.ends_at
    AND attempt.is_test = FALSE
),
attempt_totals AS (
  SELECT
    phase_number,
    COUNT(*)::integer AS total_attempts,
    COUNT(*) FILTER (WHERE passed = TRUE)::integer
      AS approved_attempts,
    ROUND(AVG(score))::integer AS average_score,
    SUM(correct_answers)::integer AS correct_answers,
    SUM(wrong_answers)::integer AS wrong_answers
  FROM attempts
  GROUP BY phase_number
),
progress_totals AS (
  SELECT
    progress.phase_number,
    COUNT(*) FILTER (
      WHERE progress.status IN ('IN_PROGRESS', 'COMPLETED')
    )::integer AS students_reached,
    COUNT(*) FILTER (
      WHERE progress.status = 'COMPLETED'
    )::integer AS students_completed
  FROM student_progress AS progress
  INNER JOIN students ON students.firebase_uid = progress.user_uid
  WHERE progress.phase_number BETWEEN 1 AND 4
  GROUP BY progress.phase_number
)
SELECT
  phases.phase_number AS "phaseNumber",
  COALESCE(progress_totals.students_reached, 0)::integer
    AS "studentsReached",
  COALESCE(progress_totals.students_completed, 0)::integer
    AS "studentsCompleted",
  COALESCE(attempt_totals.total_attempts, 0)::integer
    AS "totalAttempts",
  COALESCE(attempt_totals.approved_attempts, 0)::integer
    AS "approvedAttempts",
  COALESCE(attempt_totals.average_score, 0)::integer
    AS "averageScore",
  COALESCE(attempt_totals.correct_answers, 0)::integer
    AS "correctAnswers",
  COALESCE(attempt_totals.wrong_answers, 0)::integer
    AS "wrongAnswers"
FROM phases
LEFT JOIN attempt_totals
  ON attempt_totals.phase_number = phases.phase_number
LEFT JOIN progress_totals
  ON progress_totals.phase_number = phases.phase_number
ORDER BY phases.phase_number ASC
    
"""

# GetTeacherDashboard.studentMetrics — params: [$periodId, { _expr: "auth.uid" }, $studentLimit]
GET_TEACHER_DASHBOARD_STUDENT_METRICS = """
WITH authorized_teacher AS (
  SELECT 1
  FROM users AS teacher
  WHERE
    teacher.firebase_uid = %(p2)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  LIMIT 1
),
target_period AS (
  SELECT period.id, period.starts_at, period.ends_at
  FROM competition_periods AS period
  CROSS JOIN authorized_teacher
  WHERE period.id = %(p1)s::uuid
),
students AS (
  SELECT
    student.firebase_uid,
    student.preferred_name,
    student.class_group,
    student.current_phase,
    student.capi_coins
  FROM users AS student
  CROSS JOIN target_period
  WHERE
    student.role = 'STUDENT'
    AND student.profile_completed = TRUE
    AND student.class_group IN ('THIRD_DSA', 'THIRD_DSB')
),
attempt_totals AS (
  SELECT
    attempt.user_uid,
    COUNT(*)::integer AS attempts,
    ROUND(AVG(attempt.score))::integer AS average_score,
    SUM(attempt.wrong_answers)::integer AS wrong_answers,
    MAX(attempt.created_at) AS last_activity_at
  FROM activity_attempts AS attempt
  INNER JOIN students ON students.firebase_uid = attempt.user_uid
  CROSS JOIN target_period AS period
  WHERE
    attempt.created_at >= period.starts_at
    AND attempt.created_at < period.ends_at
    AND attempt.is_test = FALSE
  GROUP BY attempt.user_uid
),
point_totals AS (
  SELECT
    transaction.user_uid,
    SUM(transaction.amount)::integer AS points
  FROM capi_coin_transactions AS transaction
  INNER JOIN students ON students.firebase_uid = transaction.user_uid
  CROSS JOIN target_period AS period
  WHERE
    transaction.competition_period_id = period.id
    AND transaction.amount > 0
    AND transaction.is_test = FALSE
  GROUP BY transaction.user_uid
),
progress_totals AS (
  SELECT
    progress.user_uid,
    COUNT(*) FILTER (
      WHERE
        progress.phase_number BETWEEN 0 AND 4
        AND progress.status = 'COMPLETED'
    )::integer AS completed_steps
  FROM student_progress AS progress
  INNER JOIN students ON students.firebase_uid = progress.user_uid
  GROUP BY progress.user_uid
)
SELECT
  students.preferred_name AS "preferredName",
  students.class_group::text AS "classGroup",
  students.current_phase AS "currentPhase",
  students.capi_coins AS "capiCoins",
  COALESCE(progress_totals.completed_steps, 0)::integer
    AS "completedSteps",
  COALESCE(attempt_totals.attempts, 0)::integer AS "totalAttempts",
  COALESCE(attempt_totals.average_score, 0)::integer
    AS "averageScore",
  COALESCE(attempt_totals.wrong_answers, 0)::integer AS "wrongAnswers",
  COALESCE(point_totals.points, 0)::integer AS "totalPoints",
  attempt_totals.last_activity_at AS "lastActivityAt"
FROM students
LEFT JOIN attempt_totals
  ON attempt_totals.user_uid = students.firebase_uid
LEFT JOIN point_totals
  ON point_totals.user_uid = students.firebase_uid
LEFT JOIN progress_totals
  ON progress_totals.user_uid = students.firebase_uid
ORDER BY students.class_group ASC, students.preferred_name ASC
LIMIT LEAST(GREATEST(%(p3)s, 1), 100)
    
"""

# GetPilotExportRows.attempts — params: [$periodId]
GET_PILOT_EXPORT_ROWS_ATTEMPTS = """
SELECT
  attempt.id::text AS "attemptId",
  attempt.user_uid AS "studentUid",
  CASE users.class_group::text
    WHEN 'THIRD_DSA' THEN '3DSA'
    WHEN 'THIRD_DSB' THEN '3DSB'
    ELSE NULL
  END AS "classId",
  attempt.activity_id AS "activityId",
  attempt.phase_number AS "phaseNumber",
  attempt.score,
  attempt.passed,
  attempt.first_completion AS "firstCompletion",
  attempt.reward_amount AS "rewardAmount",
  attempt.created_at AS "createdAt"
FROM activity_attempts AS attempt
INNER JOIN users ON users.firebase_uid = attempt.user_uid
INNER JOIN competition_periods AS period ON period.id = %(p1)s::uuid
WHERE attempt.created_at >= period.starts_at
  AND attempt.created_at < period.ends_at
  AND attempt.is_test = FALSE
ORDER BY attempt.created_at ASC
    
"""

# GetPilotExportRows.transactions — params: [$periodId]
GET_PILOT_EXPORT_ROWS_TRANSACTIONS = """
SELECT
  transaction.id::text AS "transactionId",
  transaction.user_uid AS "studentUid",
  CASE transaction.class_group::text
    WHEN 'THIRD_DSA' THEN '3DSA'
    WHEN 'THIRD_DSB' THEN '3DSB'
    ELSE NULL
  END AS "classId",
  transaction.transaction_type::text AS "transactionType",
  transaction.amount,
  transaction.base_amount AS "baseAmount",
  transaction.reason,
  transaction.source_id AS "sourceId",
  transaction.phase_number AS "phaseNumber",
  transaction.created_at AS "createdAt"
FROM capi_coin_transactions AS transaction
WHERE transaction.competition_period_id = %(p1)s::uuid
  AND transaction.is_test = FALSE
ORDER BY transaction.created_at ASC
    
"""

# GetPilotExportRows.audit — params: [$periodId]
GET_PILOT_EXPORT_ROWS_AUDIT = """
SELECT
  'PEDAGOGICAL_BANK_LOAD' AS "eventType",
  load_hash AS "eventId",
  imported_at AS "occurredAt",
  jsonb_build_object(
    'sourceFile', source_file,
    'itemCount', item_count,
    'inserted', inserted_count,
    'updated', updated_count,
    'ignored', ignored_count,
    'rejected', rejected_count
  ) AS details
FROM pedagogical_bank_loads
UNION ALL
SELECT
  'COMPETITION_PERIOD' AS "eventType",
  period.id::text AS "eventId",
  period.updated_at AS "occurredAt",
  jsonb_build_object(
    'periodKey', period.period_key,
    'status', period.status::text,
    'startsAt', period.starts_at,
    'endsAt', period.ends_at,
    'timeZone', period.time_zone
  ) AS details
FROM competition_periods AS period
WHERE period.id = %(p1)s::uuid
ORDER BY "occurredAt" ASC
    
"""
