"""Oficinas: contexto do aluno, equipes, inscrição, ranking e painel.

As consultas e alterações usam o SQL do SQL Connect sem mudança
(workshop_sql.py), então só rodam no PostgreSQL.
"""
import hashlib
import secrets
import uuid

from django.conf import settings

from . import workshop_sql as q
from .sql import execute, execute_returning_first, select_first, select_rows

TRAIL_KEY = 'ciencia-delas'


def student_key(uid):
    return hashlib.sha256(str(uid).encode('utf-8')).hexdigest()[:16]


def create_join_code():
    return str(secrets.randbelow(100_000_000)).zfill(8)


def join_url(join_code):
    origins = [origin.rstrip('/') for origin in settings.CORS_ALLOWED_ORIGINS if origin.rstrip('/')]
    origin = origins[0] if origins else 'http://localhost:5173'
    return f'{origin}/completar-perfil?equipe={join_code}'


# ── Aluno ────────────────────────────────────────────────────────────────

def my_context(uid):
    return select_first(q.GET_MY_WORKSHOP_CONTEXT_MEMBERSHIP, {'p1': uid})


def team_by_join_code(join_code):
    return select_first(q.RESOLVE_WORKSHOP_TEAM_BY_JOIN_CODE_TEAM, {'p1': join_code})


def join_team(uid, email, profile):
    return execute(q.JOIN_WORKSHOP_TEAM_AND_COMPLETE_PROFILE_AFFECTED_ROWS, {
        'p1': uid,
        'p2': email,
        'p3': profile['preferred_name'],
        'p4': profile['full_name'],
        'p5': profile['class_name'],
        'p6': profile['join_code'],
        'p7': profile['avatar_id'],
        'p8': profile['avatar_url'],
    })


def assign_school_from_workshop(uid):
    return execute(q.ASSIGN_STUDENT_SCHOOL_FROM_WORKSHOP_AFFECTED_ROWS, {'p1': uid})


def rankings(event_id):
    params = {'p1': event_id}
    return {
        'individualRanking': select_rows(q.GET_WORKSHOP_RANKINGS_INDIVIDUAL_RANKING, params),
        'teamRanking': select_rows(q.GET_WORKSHOP_RANKINGS_TEAM_RANKING, params),
    }


# ── Professor ────────────────────────────────────────────────────────────

def list_events(teacher_uid):
    return select_rows(q.LIST_WORKSHOP_EVENTS_FOR_TEACHER_EVENTS, {'p1': teacher_uid})


def find_event_by_period(teacher_uid, period_id):
    return next(
        (event for event in list_events(teacher_uid) if event.get('competitionPeriodId') == period_id),
        None,
    )


def create_event(teacher_uid, period_id, name, trail_key=TRAIL_KEY):
    return execute(q.CREATE_WORKSHOP_EVENT_AFFECTED_ROWS, {
        'p1': str(uuid.uuid4()), 'p2': teacher_uid, 'p3': period_id, 'p4': name, 'p5': trail_key,
    })


def create_workshop_period(teacher_uid, period_id, data):
    return execute_returning_first(q.CREATE_WORKSHOP_COMPETITION_PERIOD_CREATED_PERIOD, {
        'p1': period_id,
        'p2': data['name'],
        'p3': data['starts_at'],
        'p4': data['ends_at'],
        'p5': data['status'],
        'p6': teacher_uid,
    })


def list_teams(teacher_uid, event_id):
    teams = select_rows(q.LIST_WORKSHOP_TEAMS_FOR_TEACHER_TEAMS, {'p1': teacher_uid, 'p2': event_id})
    return [{**team, 'joinUrl': join_url(team['joinCode'])} for team in teams]


def create_team(teacher_uid, event_id, team_id, name, join_code):
    return execute(q.CREATE_WORKSHOP_TEAM_AFFECTED_ROWS, {
        'p1': team_id, 'p2': teacher_uid, 'p3': event_id, 'p4': name, 'p5': join_code,
    })


def delete_empty_team(teacher_uid, event_id, team_id):
    return execute(q.DELETE_EMPTY_WORKSHOP_TEAM_AFFECTED_ROWS, {
        'p1': teacher_uid, 'p2': event_id, 'p3': team_id,
    })


def _without_uid(row):
    """Troca o UID do aluno por uma chave pseudônima, no fim do objeto."""
    student = {key: value for key, value in row.items() if key != 'studentUid'}
    student['key'] = student_key(row.get('studentUid'))
    return student


def teacher_dashboard(teacher_uid, event_id):
    params = {'p1': teacher_uid, 'p2': event_id}
    summary = select_first(q.GET_WORKSHOP_TEACHER_DASHBOARD_SUMMARY, params)
    if summary is None:
        return None
    ranking = rankings(event_id)
    return {
        'activityMetrics': select_rows(q.GET_WORKSHOP_TEACHER_DASHBOARD_ACTIVITY_METRICS, params),
        'studentMetrics': [
            _without_uid(row) for row in select_rows(q.GET_WORKSHOP_TEACHER_DASHBOARD_STUDENT_METRICS, params)
        ],
        'summary': summary,
        'individualRanking': [_without_uid(row) for row in ranking['individualRanking']],
        'teamRanking': ranking['teamRanking'],
    }
