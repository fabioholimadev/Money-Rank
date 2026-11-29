"""Fase 2: regras de período, acesso a atividades, exportação e rotas.

O SQL bruto do ranking e do painel só roda no PostgreSQL; aqui ele é
substituído por dados fixos e a equivalência com a API Node é conferida por
scripts/compare_phase2.py no banco real.
"""
import io
from datetime import datetime, timedelta, timezone
from unittest import mock

from django.test import SimpleTestCase
from django.utils import timezone as dj_timezone
from openpyxl import load_workbook

from core.activity_access import activity_access_summary, can_access_activity
from core.models import CompetitionPeriod, TestRun, User
from core.serializers import pg_timestamp, typed_timestamp
from core.services import export as export_service
from core.services.periods import allowed_period_actions, local_clock, period_state_from_periods
from core.services.sql import PostgresRequired, select_rows, sorted_keys

from .test_api import STUDENT, TEACHER, ApiTestCase

NOW = datetime(2026, 11, 29, 15, 0, tzinfo=timezone.utc)


def period(pid, status, start_hours, end_hours, **extra):
    return {
        'id': pid,
        'name': f'P {pid}',
        'status': status,
        'startsAt': (NOW + timedelta(hours=start_hours)).isoformat().replace('+00:00', 'Z'),
        'endsAt': (NOW + timedelta(hours=end_hours)).isoformat().replace('+00:00', 'Z'),
        **extra,
    }


class PeriodStateTests(SimpleTestCase):
    def test_no_periods_is_closed(self):
        state = period_state_from_periods([], NOW)
        self.assertEqual((state['state'], state['reason']), ('CLOSED', 'no_open_period'))
        self.assertIsNone(state['nextPeriod'])
        self.assertEqual(state['hm'], '12:00')  # Fortaleza é UTC-3

    def test_future_period_is_before(self):
        state = period_state_from_periods([period('b', 'SCHEDULED', 2, 4)], NOW)
        self.assertEqual((state['state'], state['reason']), ('BEFORE', 'next_period_not_started'))
        self.assertEqual(state['selectedPeriodId'], 'b')
        self.assertEqual(state['nextPeriod']['startsAt'], '2026-11-29T17:00:00.000Z')

    def test_open_window(self):
        scheduled = period_state_from_periods([period('a', 'scheduled', -1, 1, periodKey='k')], NOW)
        self.assertEqual((scheduled['state'], scheduled['reason']), ('ACTIVE', 'scheduled_window_open'))
        self.assertEqual(scheduled['periodKey'], 'k')
        active = period_state_from_periods([period('a', 'ACTIVE', -1, 1)], NOW)
        self.assertEqual(active['reason'], 'manually_active_window_open')
        paused = period_state_from_periods([period('a', 'PAUSED', -1, 1)], NOW)
        self.assertEqual((paused['state'], paused['reason']), ('PAUSED', 'period_paused_by_teacher'))

    def test_draft_closed_and_invalid_windows_are_ignored(self):
        periods = [
            period('d', 'DRAFT', -1, 1),
            period('c', 'CLOSED', -1, 1),
            period('x', 'ACTIVE', 1, -1),
            {'id': 'y', 'status': 'ACTIVE', 'startsAt': 'nada', 'endsAt': None},
        ]
        self.assertEqual(period_state_from_periods(periods, NOW)['state'], 'CLOSED')

    def test_earliest_open_window_wins(self):
        periods = [period('late', 'ACTIVE', -1, 2), period('early', 'ACTIVE', -2, 2)]
        self.assertEqual(period_state_from_periods(periods, NOW)['selectedPeriodId'], 'early')

    def test_local_clock_uses_period_zone(self):
        self.assertEqual(local_clock(NOW, 'America/Sao_Paulo'), '12:00')
        self.assertEqual(local_clock(datetime(2026, 1, 1, 3, 5, tzinfo=timezone.utc)), '00:05')


class AllowedActionsTests(SimpleTestCase):
    def test_closed_has_no_actions(self):
        self.assertEqual(allowed_period_actions(period('a', 'CLOSED', -1, 1), [], NOW), [])

    def test_draft_inside_window(self):
        draft = period('a', 'DRAFT', -1, 1)
        self.assertEqual(allowed_period_actions(draft, [draft], NOW), ['SCHEDULED', 'ACTIVE', 'CLOSED'])

    def test_scheduled_inside_window_with_another_active(self):
        scheduled = period('a', 'SCHEDULED', -1, 1)
        other = period('b', 'ACTIVE', -5, 5)
        self.assertEqual(allowed_period_actions(scheduled, [scheduled, other], NOW), ['DRAFT', 'PAUSED', 'CLOSED'])

    def test_past_draft_can_only_close(self):
        draft = period('a', 'DRAFT', -3, -1)
        self.assertEqual(allowed_period_actions(draft, [draft], NOW), ['CLOSED'])

    def test_active_and_paused(self):
        active = period('a', 'ACTIVE', -1, 1)
        self.assertEqual(allowed_period_actions(active, [active], NOW), ['PAUSED', 'CLOSED'])
        paused = period('a', 'PAUSED', -1, 1)
        self.assertEqual(allowed_period_actions(paused, [paused], NOW), ['ACTIVE', 'CLOSED'])


class ActivityAccessTests(SimpleTestCase):
    user = {'uid': 'prof-1', 'classId': None}
    grant = {'id': 'run-1', 'status': 'ACTIVE', 'createdByUid': 'prof-1', 'endsAt': '2026-11-29T16:00:00+00:00'}

    def test_standard_access_attributes_active_period(self):
        result = can_access_activity(
            user=self.user, current_period={'state': 'ACTIVE', 'selectedPeriodId': 'p'}, test_grant=None, now=NOW,
        )
        self.assertEqual((result['source'], result['reason'], result['periodId']), ('STANDARD_ACTIVITY', 'activity_available', 'p'))
        closed = can_access_activity(user=self.user, current_period={'state': 'BEFORE', 'selectedPeriodId': 'p'}, test_grant=None, now=NOW)
        self.assertIsNone(closed['periodId'])

    def test_test_grant_only_for_owner_and_before_end(self):
        granted = can_access_activity(user=self.user, current_period=None, test_grant=self.grant, now=NOW)
        self.assertEqual(granted['source'], 'TEST_RUN')
        other = can_access_activity(user={'uid': 'x'}, current_period=None, test_grant=self.grant, now=NOW)
        self.assertEqual(other['source'], 'STANDARD_ACTIVITY')
        expired = can_access_activity(user=self.user, current_period=None, test_grant=self.grant, now=NOW + timedelta(hours=2))
        self.assertEqual(expired['source'], 'STANDARD_ACTIVITY')

    def test_test_session_is_isolated(self):
        blocked = can_access_activity(
            user=self.user, current_period=None, test_grant=None, session={'isTest': True, 'testRunId': 'run-1'}, now=NOW,
        )
        self.assertFalse(blocked['allowed'])
        self.assertEqual(blocked['reason'], 'test_run_expired_or_mismatched')
        allowed = can_access_activity(
            user=self.user, current_period=None, test_grant=self.grant,
            session={'isTest': True, 'testRunId': 'run-1'}, operation='SUBMIT', now=NOW,
        )
        self.assertTrue(allowed['allowed'])

    def test_summary(self):
        summary = activity_access_summary(user=self.user, current_period=None, test_grant=None, now=NOW)
        self.assertEqual(summary, {
            'canStartActivity': True, 'canSubmitActivity': True,
            'accessSource': 'STANDARD_ACTIVITY', 'reason': 'activity_available',
        })


class FormatTests(SimpleTestCase):
    def test_timestamp_formats_match_sql_connect(self):
        value = datetime(2026, 11, 28, 16, 36, 25, 878000, tzinfo=timezone.utc)
        self.assertEqual(pg_timestamp(value), '2026-11-28T16:36:25.878+00:00')
        self.assertEqual(pg_timestamp(value.replace(microsecond=0)), '2026-11-28T16:36:25+00:00')
        self.assertEqual(typed_timestamp(value.replace(microsecond=0)), '2026-11-28T16:36:25.000000Z')

    def test_sorted_keys_is_recursive(self):
        self.assertEqual(list(sorted_keys({'b': 1, 'a': {'d': 1, 'c': 2}})), ['a', 'b'])
        self.assertEqual(list(sorted_keys({'a': {'d': 1, 'c': 2}})['a']), ['c', 'd'])

    def test_raw_sql_refuses_sqlite(self):
        with self.assertRaises(PostgresRequired):
            select_rows('SELECT 1', {})


class ExportFormatTests(SimpleTestCase):
    def test_normalize_row_hides_answers_and_uid(self):
        row = export_service.normalize_row({
            'classGroup': 'THIRD_DSB', 'correctAnswers': 3, 'details': {'a': 1}, 'studentUid': 'u1', 'wrongAnswers': 1,
        })
        self.assertEqual(list(row), ['details', 'studentId', 'classId'])
        self.assertEqual(row['classId'], '3DSB')
        self.assertEqual(row['details'], '{"a":1}')
        self.assertEqual(row['studentId'], export_service.pseudonymize('u1'))
        self.assertEqual(len(row['studentId']), 16)

    def test_class_filter_keeps_rows_without_class(self):
        rows = [{'classId': '3DSA'}, {'classId': '3DSB'}, {'classId': None}]
        self.assertEqual(export_service.filter_rows(rows, '3DSA'), [{'classId': '3DSA'}, {'classId': None}])

    def test_workbook_layout(self):
        sheets = export_service.build_sheets('p-1', 'TODAS', {'summary': {'totalPoints': 5}}, {})
        workbook = load_workbook(io.BytesIO(export_service.build_workbook(sheets)))
        self.assertEqual(workbook.sheetnames, ['Resumo', 'Alunos', 'Tentativas', 'Atividades', 'Transações', 'Auditoria'])
        resumo = workbook['Resumo']
        self.assertEqual([cell.value for cell in resumo[1]], ['periodId', 'classFilter', 'totalPoints'])
        self.assertEqual(resumo.freeze_panes, 'A2')
        self.assertTrue(resumo['A1'].font.bold)
        self.assertEqual(workbook['Alunos']['A1'].value, 'sem_dados')


DASHBOARD = {
    'classMetrics': [], 'phaseMetrics': [{'phaseNumber': 1, 'correctAnswers': 2}],
    'studentMetrics': [{'classGroup': 'THIRD_DSA', 'preferredName': 'Ana'}], 'summary': {'totalPoints': 0},
}
RANKING = {
    'classRanking': [{'classGroup': 'THIRD_DSA', 'position': 1}],
    'individualRanking': [{'classGroup': 'THIRD_DSA', 'preferredName': 'Ana'}, {'classGroup': 'THIRD_DSB', 'preferredName': 'Bia'}],
}


class Phase2RouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(TEACHER, 'Prof Teste')
        User.objects.filter(uid=TEACHER['uid']).update(role='TEACHER')
        self.complete_profile(STUDENT, 'Aluna')
        now = dj_timezone.now()
        self.open = CompetitionPeriod.objects.create(
            name='Aberto', status='SCHEDULED', starts_at=now - timedelta(hours=1), ends_at=now + timedelta(hours=1),
        )
        CompetitionPeriod.objects.create(name='Rascunho', status='DRAFT', starts_at=now, ends_at=now + timedelta(days=1))
        CompetitionPeriod.objects.create(
            name='Oficina', scope='WORKSHOP', status='ACTIVE', starts_at=now - timedelta(hours=1), ends_at=now + timedelta(hours=1),
        )

    def test_student_period(self):
        body = self.call(STUDENT, 'get', '/api/period').json()
        self.assertEqual(body['state'], 'ACTIVE')
        self.assertEqual(body['reason'], 'activity_available')
        self.assertEqual(body['selectedPeriodId'], str(self.open.id))
        self.assertEqual([item['name'] for item in body['periods']], ['Aberto'])
        self.assertEqual(body['classId'], '3DSA')
        self.assertEqual(body['testMode'], {'active': False})
        self.assertTrue(body['canStartActivity'])

    def test_teacher_test_run_and_expiry(self):
        now = dj_timezone.now()
        stale = TestRun.objects.create(
            created_by_uid=TEACHER['uid'], status='ACTIVE', active_slot='x', duration_minutes=5,
            starts_at=now - timedelta(hours=2), ends_at=now - timedelta(hours=1),
        )
        run = TestRun.objects.create(
            created_by_uid=TEACHER['uid'], duration_minutes=30, starts_at=now - timedelta(minutes=1), ends_at=now + timedelta(minutes=29),
        )
        body = self.call(TEACHER, 'get', '/api/period').json()
        self.assertEqual(body['reason'], 'teacher_test_grant_active')
        self.assertEqual(body['testMode']['testRunId'], str(run.id))
        stale.refresh_from_db()
        self.assertEqual((stale.status, stale.active_slot, stale.ended_at), ('EXPIRED', None, stale.ends_at))

    def test_period_without_profile_is_internal_error(self):
        response = self.call({'uid': 'sem-perfil', 'email': 'x@teste.local'}, 'get', '/api/period')
        self.assertEqual(response.status_code, 500)
        self.assertEqual(response.json()['error'], 'internal_error')

    def test_teacher_periods(self):
        body = self.call(TEACHER, 'get', '/api/teacher/periods?limit=1').json()
        self.assertEqual(len(body['periods']), 1)
        self.assertEqual(body['periods'][0]['name'], 'Rascunho')
        body = self.call(TEACHER, 'get', '/api/teacher/periods').json()
        recognized = [item['name'] for item in body['periods'] if item['recognizedByApi']]
        self.assertEqual(recognized, ['Aberto'])
        self.assertEqual(body['recognizedPeriod']['state'], 'ACTIVE')
        self.assertEqual(self.call(STUDENT, 'get', '/api/teacher/periods').status_code, 403)

    @mock.patch('core.services.reports.global_rankings', return_value=RANKING)
    def test_ranking_filters_by_class(self, _):
        body = self.call(STUDENT, 'get', '/api/ranking?classId=3dsb').json()
        self.assertEqual(body['classId'], '3DSB')
        self.assertEqual([row['preferredName'] for row in body['individualRanking']], ['Bia'])
        self.assertEqual(body['scope'], 'ALL_TIME')
        self.assertEqual(len(self.call(STUDENT, 'get', '/api/ranking').json()['individualRanking']), 2)

    @mock.patch('core.services.reports.teacher_dashboard', return_value=DASHBOARD)
    def test_dashboard(self, _):
        self.assertEqual(self.call(TEACHER, 'get', f'/api/teacher/dashboard?periodId={self.open.id}').json(), DASHBOARD)
        invalid = self.call(TEACHER, 'get', '/api/teacher/dashboard?periodId=abc')
        self.assertEqual((invalid.status_code, invalid.json()['error']), (400, 'invalid_period_id'))

    @mock.patch('core.services.reports.pilot_export_rows', return_value={'attempts': [], 'audit': [], 'transactions': []})
    @mock.patch('core.services.reports.teacher_dashboard', return_value=DASHBOARD)
    def test_export(self, *_):
        response = self.call(TEACHER, 'get', '/api/export.xlsx?classId=3dsa')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Disposition'], 'attachment; filename="money-rank-3dsa.xlsx"')
        workbook = load_workbook(io.BytesIO(response.content))
        self.assertEqual(workbook['Resumo']['A2'].value, str(self.open.id))
        self.assertEqual([cell.value for cell in workbook['Atividades'][1]], ['phaseNumber'])
        bad = self.call(TEACHER, 'get', '/api/export.xlsx?classId=X')
        self.assertEqual((bad.status_code, bad.json()['error']), (400, 'invalid_class_filter'))

    def test_export_without_open_period(self):
        CompetitionPeriod.objects.filter(pk=self.open.pk).update(status='DRAFT')
        response = self.call(TEACHER, 'get', '/api/export.xlsx')
        self.assertEqual(response.status_code, 409)
        self.assertEqual(response.json()['message'], 'Não existe período oficial ativo para exportação.')
