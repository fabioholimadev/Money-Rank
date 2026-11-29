"""SQL copiado sem alteração de dataconnect/connector (queries.gql e mutations.gql).

Operações de oficina. Os parâmetros $N viraram %(pN)s e o % literal virou %%,
como pede o psycopg. Gerado por script; não editar à mão.
"""

# GetMyWorkshopContext.membership — params: [$studentUid]
GET_MY_WORKSHOP_CONTEXT_MEMBERSHIP = """
SELECT
  membership.event_id::text AS "eventId",
  event.name AS "eventName",
  event.trail_key AS "trailKey",
  event.status::text AS "eventStatus",
  event.competition_period_id::text AS "competitionPeriodId",
  period.status::text AS "periodStatus",
  period.starts_at AS "startsAt",
  period.ends_at AS "endsAt",
  membership.team_id::text AS "teamId",
  team.name AS "teamName",
  team.join_code AS "teamCode",
  membership.full_name AS "fullName",
  membership.class_name AS "className",
  membership.joined_at AS "joinedAt"
FROM workshop_memberships AS membership
INNER JOIN workshop_events AS event ON event.id = membership.event_id
INNER JOIN workshop_teams AS team ON team.id = membership.team_id
INNER JOIN competition_periods AS period
  ON period.id = event.competition_period_id
WHERE membership.user_uid = %(p1)s
  AND event.status <> 'CLOSED'
  AND period.status <> 'CLOSED'
  AND team.active = TRUE
ORDER BY membership.joined_at DESC
LIMIT 1
    
"""

# ResolveWorkshopTeamByJoinCode.team — params: [$joinCode]
RESOLVE_WORKSHOP_TEAM_BY_JOIN_CODE_TEAM = """
SELECT
  team.id::text AS "teamId",
  team.name AS "teamName",
  team.join_code AS "teamCode",
  event.id::text AS "eventId",
  event.name AS "eventName",
  event.trail_key AS "trailKey",
  event.status::text AS "eventStatus",
  event.competition_period_id::text AS "competitionPeriodId",
  period.status::text AS "periodStatus",
  period.starts_at AS "startsAt",
  period.ends_at AS "endsAt"
FROM workshop_teams AS team
INNER JOIN workshop_events AS event ON event.id = team.event_id
INNER JOIN competition_periods AS period
  ON period.id = event.competition_period_id
WHERE team.join_code = %(p1)s
  AND team.active = TRUE
  AND event.status = 'ACTIVE'
  AND period.status <> 'CLOSED'
  AND period.ends_at > CURRENT_TIMESTAMP
LIMIT 1
    
"""

# ListWorkshopEventsForTeacher.events — params: [$actorUid]
LIST_WORKSHOP_EVENTS_FOR_TEACHER_EVENTS = """
SELECT
  event.id::text AS id,
  event.name,
  event.trail_key AS "trailKey",
  event.status::text AS status,
  event.competition_period_id::text AS "competitionPeriodId",
  period.name AS "periodName",
  period.status::text AS "periodStatus",
  period.starts_at AS "startsAt",
  period.ends_at AS "endsAt",
  COUNT(DISTINCT team.id)::integer AS "teamCount",
  COUNT(DISTINCT membership.user_uid)::integer AS "participantCount",
  period.scope::text AS "periodScope",
  event.school_id::text AS "schoolId",
  school.name AS "schoolName",
  creator.preferred_name AS "createdByName",
  (event.created_by_uid = %(p1)s) AS "createdByMe",
  event.created_at AS "createdAt"
FROM workshop_events AS event
INNER JOIN users AS teacher
  ON teacher.firebase_uid = %(p1)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
INNER JOIN competition_periods AS period
  ON period.id = event.competition_period_id
LEFT JOIN schools AS school ON school.id = event.school_id
LEFT JOIN users AS creator ON creator.firebase_uid = event.created_by_uid
LEFT JOIN workshop_teams AS team ON team.event_id = event.id
LEFT JOIN workshop_memberships AS membership
  ON membership.event_id = event.id
WHERE
  event.created_by_uid = teacher.firebase_uid
  OR (teacher.school_id IS NOT NULL AND event.school_id = teacher.school_id)
  OR (teacher.school_id IS NULL AND event.school_id IS NULL)
GROUP BY event.id, period.id, school.id, creator.firebase_uid
ORDER BY event.created_at DESC
    
"""

# ListWorkshopTeamsForTeacher.teams — params: [$actorUid, $eventId]
LIST_WORKSHOP_TEAMS_FOR_TEACHER_TEAMS = """
SELECT
  team.id::text AS id,
  team.event_id::text AS "eventId",
  team.name,
  team.join_code AS "joinCode",
  team.active,
  COUNT(DISTINCT membership.user_uid)::integer AS "memberCount",
  COALESCE(SUM(transaction.amount), 0)::integer AS "capiCoins",
  team.created_at AS "createdAt"
FROM workshop_teams AS team
INNER JOIN users AS teacher
  ON teacher.firebase_uid = %(p1)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
LEFT JOIN workshop_memberships AS membership ON membership.team_id = team.id
LEFT JOIN capi_coin_transactions AS transaction
  ON transaction.user_uid = membership.user_uid
  AND transaction.competition_period_id = (
    SELECT event.competition_period_id
    FROM workshop_events AS event
    WHERE event.id = team.event_id
  )
  AND transaction.is_test = FALSE
  AND EXISTS (
    SELECT 1
    FROM activity_attempts AS workshop_attempt
    WHERE workshop_attempt.id = transaction.attempt_id
      AND workshop_attempt.activity_id LIKE 'workshop-%%'
  )
WHERE team.event_id = %(p2)s::uuid
GROUP BY team.id
ORDER BY team.created_at ASC
    
"""

# GetWorkshopRankings.individualRanking — params: [$eventId]
GET_WORKSHOP_RANKINGS_INDIVIDUAL_RANKING = """
SELECT
  membership.user_uid AS "studentUid",
  users.preferred_name AS "preferredName",
  users.avatar_id::text AS "avatarId",
  users.avatar_url AS "avatarUrl",
  membership.class_name AS "className",
  membership.team_id::text AS "teamId",
  team.name AS "teamName",
  COALESCE(SUM(transaction.amount), 0)::integer AS "capiCoins",
  RANK() OVER (
    ORDER BY COALESCE(SUM(transaction.amount), 0) DESC,
      users.preferred_name ASC
  )::integer AS position
FROM workshop_memberships AS membership
INNER JOIN users ON users.firebase_uid = membership.user_uid
INNER JOIN workshop_teams AS team ON team.id = membership.team_id
INNER JOIN workshop_events AS event ON event.id = membership.event_id
LEFT JOIN capi_coin_transactions AS transaction
  ON transaction.user_uid = membership.user_uid
  AND transaction.competition_period_id = event.competition_period_id
  AND transaction.is_test = FALSE
  AND EXISTS (
    SELECT 1
    FROM activity_attempts AS workshop_attempt
    WHERE workshop_attempt.id = transaction.attempt_id
      AND workshop_attempt.activity_id LIKE 'workshop-%%'
  )
WHERE membership.event_id = %(p1)s::uuid
GROUP BY membership.user_uid, users.preferred_name, users.avatar_id,
  users.avatar_url, membership.class_name, membership.team_id, team.name
ORDER BY position ASC, users.preferred_name ASC
    
"""

# GetWorkshopRankings.teamRanking — params: [$eventId]
GET_WORKSHOP_RANKINGS_TEAM_RANKING = """
SELECT
  team.id::text AS "teamId",
  team.name AS "teamName",
  COUNT(DISTINCT membership.user_uid)::integer AS "memberCount",
  COALESCE(SUM(transaction.amount), 0)::integer AS "capiCoins",
  RANK() OVER (
    ORDER BY COALESCE(SUM(transaction.amount), 0) DESC, team.name ASC
  )::integer AS position
FROM workshop_teams AS team
INNER JOIN workshop_events AS event ON event.id = team.event_id
LEFT JOIN workshop_memberships AS membership ON membership.team_id = team.id
LEFT JOIN capi_coin_transactions AS transaction
  ON transaction.user_uid = membership.user_uid
  AND transaction.competition_period_id = event.competition_period_id
  AND transaction.is_test = FALSE
  AND EXISTS (
    SELECT 1
    FROM activity_attempts AS workshop_attempt
    WHERE workshop_attempt.id = transaction.attempt_id
      AND workshop_attempt.activity_id LIKE 'workshop-%%'
  )
WHERE team.event_id = %(p1)s::uuid
GROUP BY team.id, team.name
ORDER BY position ASC, team.name ASC
    
"""

# GetWorkshopTeacherDashboard.summary — params: [$actorUid, $eventId]
GET_WORKSHOP_TEACHER_DASHBOARD_SUMMARY = """
WITH authorized_event AS (
  SELECT
    event.id,
    event.competition_period_id,
    period.starts_at,
    period.ends_at
  FROM workshop_events AS event
  INNER JOIN competition_periods AS period
    ON period.id = event.competition_period_id
  INNER JOIN users AS teacher
    ON teacher.firebase_uid = %(p1)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  WHERE event.id = %(p2)s::uuid
  LIMIT 1
), members AS (
  SELECT membership.user_uid
  FROM workshop_memberships AS membership
  INNER JOIN authorized_event ON authorized_event.id = membership.event_id
), attempts AS (
  SELECT attempt.*
  FROM activity_attempts AS attempt
  INNER JOIN members ON members.user_uid = attempt.user_uid
  CROSS JOIN authorized_event
  WHERE attempt.activity_id LIKE 'workshop-%%'
    AND attempt.is_test = FALSE
    AND attempt.created_at >= authorized_event.starts_at
    AND attempt.created_at < authorized_event.ends_at
), points AS (
  SELECT transaction.amount
  FROM capi_coin_transactions AS transaction
  INNER JOIN attempts ON attempts.id = transaction.attempt_id
  CROSS JOIN authorized_event
  WHERE transaction.competition_period_id = authorized_event.competition_period_id
    AND transaction.is_test = FALSE
    AND transaction.amount > 0
)
SELECT
  (SELECT COUNT(*) FROM members)::integer AS "totalStudents",
  (SELECT COUNT(*) FROM workshop_teams AS team
    INNER JOIN authorized_event ON authorized_event.id = team.event_id
    WHERE team.active = TRUE)::integer AS "totalTeams",
  (SELECT COUNT(DISTINCT user_uid) FROM attempts)::integer AS "participatingStudents",
  (SELECT COUNT(*) FROM attempts)::integer AS "totalAttempts",
  COALESCE((SELECT ROUND(AVG(score)) FROM attempts), 0)::integer AS "averageScore",
  COALESCE((SELECT SUM(correct_answers) FROM attempts), 0)::integer AS "correctAnswers",
  COALESCE((SELECT SUM(wrong_answers) FROM attempts), 0)::integer AS "wrongAnswers",
  COALESCE((SELECT SUM(amount) FROM points), 0)::integer AS "totalPoints"
FROM authorized_event
    
"""

# GetWorkshopTeacherDashboard.activityMetrics — params: [$actorUid, $eventId]
GET_WORKSHOP_TEACHER_DASHBOARD_ACTIVITY_METRICS = """
WITH authorized_event AS (
  SELECT event.id, period.starts_at, period.ends_at
  FROM workshop_events AS event
  INNER JOIN competition_periods AS period
    ON period.id = event.competition_period_id
  INNER JOIN users AS teacher
    ON teacher.firebase_uid = %(p1)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  WHERE event.id = %(p2)s::uuid
  LIMIT 1
), phases AS (
  SELECT GENERATE_SERIES(1, 4)::integer AS phase_number
), attempts AS (
  SELECT attempt.*
  FROM activity_attempts AS attempt
  INNER JOIN workshop_memberships AS membership
    ON membership.user_uid = attempt.user_uid
  INNER JOIN authorized_event
    ON authorized_event.id = membership.event_id
  WHERE attempt.activity_id LIKE 'workshop-%%'
    AND attempt.is_test = FALSE
    AND attempt.created_at >= authorized_event.starts_at
    AND attempt.created_at < authorized_event.ends_at
), totals AS (
  SELECT
    phase_number,
    COUNT(*)::integer AS total_attempts,
    COUNT(DISTINCT user_uid)::integer AS participants,
    ROUND(AVG(score))::integer AS average_score,
    SUM(correct_answers)::integer AS correct_answers,
    SUM(wrong_answers)::integer AS wrong_answers
  FROM attempts
  GROUP BY phase_number
)
SELECT
  phases.phase_number AS "phaseNumber",
  COALESCE(totals.total_attempts, 0)::integer AS "totalAttempts",
  COALESCE(totals.participants, 0)::integer AS participants,
  COALESCE(totals.average_score, 0)::integer AS "averageScore",
  COALESCE(totals.correct_answers, 0)::integer AS "correctAnswers",
  COALESCE(totals.wrong_answers, 0)::integer AS "wrongAnswers"
FROM phases
CROSS JOIN authorized_event
LEFT JOIN totals ON totals.phase_number = phases.phase_number
ORDER BY phases.phase_number ASC
    
"""

# GetWorkshopTeacherDashboard.studentMetrics — params: [$actorUid, $eventId]
GET_WORKSHOP_TEACHER_DASHBOARD_STUDENT_METRICS = """
WITH authorized_event AS (
  SELECT event.id, event.competition_period_id, period.starts_at, period.ends_at
  FROM workshop_events AS event
  INNER JOIN competition_periods AS period
    ON period.id = event.competition_period_id
  INNER JOIN users AS teacher
    ON teacher.firebase_uid = %(p1)s
    AND teacher.role = 'TEACHER'
    AND teacher.profile_completed = TRUE
  WHERE event.id = %(p2)s::uuid
  LIMIT 1
), members AS (
  SELECT
    membership.user_uid,
    membership.full_name,
    membership.class_name,
    membership.team_id,
    users.preferred_name,
    team.name AS team_name
  FROM workshop_memberships AS membership
  INNER JOIN authorized_event ON authorized_event.id = membership.event_id
  INNER JOIN users ON users.firebase_uid = membership.user_uid
  INNER JOIN workshop_teams AS team ON team.id = membership.team_id
), attempt_totals AS (
  SELECT
    attempt.user_uid,
    COUNT(*)::integer AS attempts,
    ROUND(AVG(attempt.score))::integer AS average_score,
    SUM(attempt.correct_answers)::integer AS correct_answers,
    SUM(attempt.wrong_answers)::integer AS wrong_answers,
    MAX(attempt.created_at) AS last_activity_at
  FROM activity_attempts AS attempt
  INNER JOIN members ON members.user_uid = attempt.user_uid
  CROSS JOIN authorized_event
  WHERE attempt.activity_id LIKE 'workshop-%%'
    AND attempt.is_test = FALSE
    AND attempt.created_at >= authorized_event.starts_at
    AND attempt.created_at < authorized_event.ends_at
  GROUP BY attempt.user_uid
), point_totals AS (
  SELECT transaction.user_uid, SUM(transaction.amount)::integer AS points
  FROM capi_coin_transactions AS transaction
  INNER JOIN activity_attempts AS attempt
    ON attempt.id = transaction.attempt_id
    AND attempt.activity_id LIKE 'workshop-%%'
  INNER JOIN members ON members.user_uid = transaction.user_uid
  CROSS JOIN authorized_event
  WHERE transaction.competition_period_id = authorized_event.competition_period_id
    AND transaction.is_test = FALSE
  GROUP BY transaction.user_uid
)
SELECT
  members.user_uid AS "studentUid",
  members.preferred_name AS "preferredName",
  members.full_name AS "fullName",
  members.class_name AS "className",
  members.team_id::text AS "teamId",
  members.team_name AS "teamName",
  COALESCE(attempt_totals.attempts, 0)::integer AS "totalAttempts",
  COALESCE(attempt_totals.average_score, 0)::integer AS "averageScore",
  COALESCE(attempt_totals.correct_answers, 0)::integer AS "correctAnswers",
  COALESCE(attempt_totals.wrong_answers, 0)::integer AS "wrongAnswers",
  COALESCE(point_totals.points, 0)::integer AS "totalPoints",
  attempt_totals.last_activity_at AS "lastActivityAt"
FROM members
LEFT JOIN attempt_totals ON attempt_totals.user_uid = members.user_uid
LEFT JOIN point_totals ON point_totals.user_uid = members.user_uid
ORDER BY members.team_name ASC, members.preferred_name ASC
    
"""

# CreateWorkshopEvent.affectedRows — params: [$eventId, $actorUid, $competitionPeriodId, $name, $trailKey]
CREATE_WORKSHOP_EVENT_AFFECTED_ROWS = """
INSERT INTO workshop_events (
  id,
  name,
  trail_key,
  status,
  competition_period_id,
  school_id,
  created_by_uid,
  created_at,
  updated_at
)
SELECT
  %(p1)s::uuid,
  %(p4)s,
  %(p5)s,
  'ACTIVE',
  period.id,
  teacher.school_id,
  teacher.firebase_uid,
  CURRENT_TIMESTAMP,
  CURRENT_TIMESTAMP
FROM users AS teacher
INNER JOIN competition_periods AS period ON period.id = %(p3)s::uuid
WHERE teacher.firebase_uid = %(p2)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
  AND period.status <> 'CLOSED'
  AND period.ends_at > CURRENT_TIMESTAMP
ON CONFLICT (competition_period_id) DO UPDATE SET
  name = EXCLUDED.name,
  trail_key = EXCLUDED.trail_key,
  status = 'ACTIVE',
  updated_at = CURRENT_TIMESTAMP
    
"""

# CreateWorkshopCompetitionPeriod.createdPeriod — params: [$periodId, $name, $startsAt, $endsAt, $status, $actorUid]
CREATE_WORKSHOP_COMPETITION_PERIOD_CREATED_PERIOD = """
INSERT INTO competition_periods (
  id, name, scope, status, active_slot, starts_at, ends_at,
  created_at, updated_at
)
SELECT
  %(p1)s::uuid,
  BTRIM(%(p2)s),
  'WORKSHOP',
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
  AND %(p4)s > CURRENT_TIMESTAMP
  AND (
    %(p5)s::competition_period_status IN ('DRAFT', 'SCHEDULED')
    OR (
      %(p5)s::competition_period_status = 'ACTIVE'
      AND %(p3)s <= CURRENT_TIMESTAMP
    )
  )
RETURNING
  id,
  name,
  scope::text AS "scope",
  status::text AS "status",
  starts_at AS "startsAt",
  ends_at AS "endsAt"
    
"""

# CreateWorkshopTeam.affectedRows — params: [$teamId, $actorUid, $eventId, $name, $joinCode]
CREATE_WORKSHOP_TEAM_AFFECTED_ROWS = """
INSERT INTO workshop_teams (
  id,
  event_id,
  name,
  join_code,
  active,
  created_by_uid,
  created_at,
  updated_at
)
SELECT
  %(p1)s::uuid,
  event.id,
  %(p4)s,
  %(p5)s,
  TRUE,
  teacher.firebase_uid,
  CURRENT_TIMESTAMP,
  CURRENT_TIMESTAMP
FROM users AS teacher
INNER JOIN workshop_events AS event ON event.id = %(p3)s::uuid
INNER JOIN competition_periods AS period
  ON period.id = event.competition_period_id
WHERE teacher.firebase_uid = %(p2)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
  AND event.status = 'ACTIVE'
  AND period.status <> 'CLOSED'
  AND period.ends_at > CURRENT_TIMESTAMP
    
"""

# DeleteEmptyWorkshopTeam.affectedRows — params: [$actorUid, $eventId, $teamId]
DELETE_EMPTY_WORKSHOP_TEAM_AFFECTED_ROWS = """
DELETE FROM workshop_teams AS team
USING workshop_events AS event,
  competition_periods AS period,
  users AS teacher
WHERE team.id = %(p3)s::uuid
  AND team.event_id = %(p2)s::uuid
  AND event.id = team.event_id
  AND period.id = event.competition_period_id
  AND teacher.firebase_uid = %(p1)s
  AND teacher.role = 'TEACHER'
  AND teacher.profile_completed = TRUE
  AND event.status = 'ACTIVE'
  AND period.status <> 'CLOSED'
  AND period.ends_at > CURRENT_TIMESTAMP
  AND NOT EXISTS (
    SELECT 1
    FROM workshop_memberships AS membership
    WHERE membership.team_id = team.id
  )
    
"""

# JoinWorkshopTeamAndCompleteProfile.affectedRows — params: [$studentUid $email $preferredName $fullName $className $joinCode $avatarId $avatarUrl]
JOIN_WORKSHOP_TEAM_AND_COMPLETE_PROFILE_AFFECTED_ROWS = """
WITH selected_team AS (
  SELECT
    team.id AS team_id,
    event.id AS event_id
  FROM workshop_teams AS team
  INNER JOIN workshop_events AS event ON event.id = team.event_id
  INNER JOIN competition_periods AS period
    ON period.id = event.competition_period_id
  WHERE team.join_code = %(p6)s
    AND team.active = TRUE
    AND event.status = 'ACTIVE'
    AND period.status <> 'CLOSED'
    AND period.ends_at > CURRENT_TIMESTAMP
  LIMIT 1
), upserted_user AS (
  INSERT INTO users (
    firebase_uid,
    email,
    preferred_name,
    class_group,
    role,
    avatar_id,
    avatar_url,
    profile_completed,
    is_test,
    origin,
    capi_coins,
    current_phase,
    current_streak,
    created_at,
    updated_at
  )
  SELECT
    %(p1)s,
    %(p2)s,
    %(p3)s,
    NULL,
    'STUDENT',
    %(p7)s::professional_avatar,
    %(p8)s,
    TRUE,
    FALSE,
    'WORKSHOP',
    0,
    0,
    0,
    CURRENT_TIMESTAMP,
    CURRENT_TIMESTAMP
  FROM selected_team
  ON CONFLICT (firebase_uid) DO UPDATE SET
    email = EXCLUDED.email,
    preferred_name = EXCLUDED.preferred_name,
    avatar_id = EXCLUDED.avatar_id,
    avatar_url = EXCLUDED.avatar_url,
    profile_completed = TRUE,
    origin = COALESCE(users.origin, 'WORKSHOP'),
    updated_at = CURRENT_TIMESTAMP
  RETURNING firebase_uid
)
INSERT INTO workshop_memberships (
  event_id,
  team_id,
  user_uid,
  full_name,
  class_name,
  joined_at,
  updated_at
)
SELECT
  selected_team.event_id,
  selected_team.team_id,
  upserted_user.firebase_uid,
  %(p4)s,
  %(p5)s,
  CURRENT_TIMESTAMP,
  CURRENT_TIMESTAMP
FROM selected_team
INNER JOIN upserted_user ON TRUE
ON CONFLICT (event_id, user_uid) DO UPDATE SET
  full_name = EXCLUDED.full_name,
  class_name = EXCLUDED.class_name,
  updated_at = CURRENT_TIMESTAMP
WHERE workshop_memberships.team_id = EXCLUDED.team_id
    
"""

# AssignStudentSchoolFromWorkshop.affectedRows — params: [$uid]
ASSIGN_STUDENT_SCHOOL_FROM_WORKSHOP_AFFECTED_ROWS = """
UPDATE users AS account
SET school_id = event.school_id, updated_at = CURRENT_TIMESTAMP
FROM workshop_memberships AS membership
INNER JOIN workshop_events AS event ON event.id = membership.event_id
WHERE
  account.firebase_uid = %(p1)s
  AND membership.user_uid = account.firebase_uid
  AND account.school_id IS NULL
  AND event.school_id IS NOT NULL
    
"""
