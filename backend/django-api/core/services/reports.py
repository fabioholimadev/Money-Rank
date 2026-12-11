"""Ranking geral, painel do professor e linhas da exportação."""
from . import report_sql as q
from .sql import select_first, select_rows

STUDENT_LIMIT = 100


def global_rankings(viewer_uid, student_limit=STUDENT_LIMIT):
    """GetGlobalRankings: o SQL só devolve linhas para quem tem perfil completo."""
    return {
        'classRanking': select_rows(q.GET_GLOBAL_RANKINGS_CLASS_RANKING, {'p1': viewer_uid}),
        'individualRanking': select_rows(
            q.GET_GLOBAL_RANKINGS_INDIVIDUAL_RANKING, {'p1': viewer_uid, 'p2': student_limit},
        ),
    }


def teacher_dashboard(teacher_uid, period_id, student_limit=STUDENT_LIMIT):
    """GetTeacherDashboard: cada consulta repete a checagem de professor no banco."""
    params = {'p1': period_id, 'p2': teacher_uid}
    return {
        'classMetrics': select_rows(q.GET_TEACHER_DASHBOARD_CLASS_METRICS, params),
        'phaseMetrics': select_rows(q.GET_TEACHER_DASHBOARD_PHASE_METRICS, params),
        'studentMetrics': select_rows(
            q.GET_TEACHER_DASHBOARD_STUDENT_METRICS, {**params, 'p3': student_limit},
        ),
        'summary': select_first(q.GET_TEACHER_DASHBOARD_SUMMARY, params),
    }


def pilot_export_rows(period_id):
    """GetPilotExportRows (uso exclusivo do backend, depois de exigir professor)."""
    params = {'p1': period_id}
    return {
        'attempts': select_rows(q.GET_PILOT_EXPORT_ROWS_ATTEMPTS, params),
        'audit': select_rows(q.GET_PILOT_EXPORT_ROWS_AUDIT, params),
        'transactions': select_rows(q.GET_PILOT_EXPORT_ROWS_TRANSACTIONS, params),
    }
