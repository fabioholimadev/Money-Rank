"""Fase 5: períodos do professor, modo de teste e diagnóstico.

O SQL das mutações só roda no PostgreSQL e é substituído por dublês; a
equivalência com a API Node é conferida por scripts/compare_phase5.py.
"""
from datetime import datetime, timezone
from unittest import mock

from django.test import SimpleTestCase

from core import period_validation as v
from core.engine.js import EngineError
from core.models import User
from core.services import teacher_tools as service

from .test_api import STUDENT, TEACHER, ApiTestCase

PERIOD_ID = '3f2a9c1e-5b7d-4e8f-9a0b-1c2d3e4f5a6b'
WINDOW = {'startsAt': '2300-03-01T10:00:00.123456Z', 'endsAt': '2300-03-01T12:00:00Z'}


class PeriodValidationTests(SimpleTestCase):
    def assert_message(self, message, func, *args):
        with self.assertRaises(EngineError) as raised:
            func(*args)
        self.assertEqual(raised.exception.message, message)

    def test_create(self):
        data = v.normalize_create_input({'name': '  Período   1 ', 'status': ' scheduled ', **WINDOW})
        self.assertEqual((data['name'], data['status']), ('Período 1', 'SCHEDULED'))
        self.assertEqual(data['startsAt'], datetime(2300, 3, 1, 10, 0, 0, 123000, tzinfo=timezone.utc))
        self.assertEqual(v.normalize_create_input({'name': 'Período', **WINDOW})['status'], 'DRAFT')
        self.assert_message('Um novo período deve iniciar como DRAFT ou SCHEDULED.', v.normalize_create_input, {'status': 'ACTIVE'})
        self.assert_message('O nome do período deve ter entre 3 e 80 caracteres.', v.normalize_create_input, {'name': 7, **WINDOW})
        self.assert_message('O início precisa ser uma data e hora válida.', v.normalize_create_input,
                            {'name': 'Período', 'startsAt': ' ', 'endsAt': WINDOW['endsAt']})
        self.assert_message('O fim precisa ser uma data e hora válida.', v.normalize_create_input,
                            {'name': 'Período', 'startsAt': WINDOW['startsAt']})
        self.assert_message('O fim do período precisa ser posterior ao início.', v.normalize_create_input,
                            {'name': 'Período', 'startsAt': WINDOW['endsAt'], 'endsAt': WINDOW['endsAt']})

    def test_uuid_status_and_delete(self):
        compact = PERIOD_ID.replace('-', '').upper()
        self.assertEqual(v.normalize_delete_input({'periodId': f' {compact} '})['periodId'], PERIOD_ID)
        self.assertEqual(v.normalize_status_input({'periodId': PERIOD_ID, 'status': 'paused'})['status'], 'PAUSED')
        self.assert_message('O status solicitado para o período é inválido.', v.normalize_status_input, {'periodId': PERIOD_ID})
        self.assert_message('O período informado é inválido.', v.normalize_status_input, {'status': 'CLOSED'})
        self.assert_message('O período informado é inválido.', v.normalize_update_input, {'periodId': 'x'})

    def test_test_duration(self):
        self.assertEqual(v.normalize_test_duration(None), 60)
        self.assertEqual(v.normalize_test_duration(''), 60)
        self.assertEqual(v.normalize_test_duration('30'), 30)
        self.assertEqual(v.normalize_test_duration(120.0), 120)
        for value in (4, 121, '12x', True, 7.5):
            with self.subTest(value=value):
                self.assert_message('A duração do teste deve estar entre 5 e 120 minutos.', v.normalize_test_duration, value)


class TeacherRouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(TEACHER, 'Prof Teste')
        User.objects.filter(uid=TEACHER['uid']).update(role='TEACHER')
        self.complete_profile(STUDENT, 'Aluna')

    def test_actions_access(self):
        self.assertEqual(self.call(STUDENT, 'post', '/api/actions/teacher-period-create', {}).status_code, 403)
        unknown = self.call(STUDENT, 'post', '/api/actions/nada', {})
        self.assertEqual((unknown.status_code, unknown.json()['error']), (404, 'unknown_action'))
        self.assertEqual(self.call(STUDENT, 'post', '/api/actions/teacher-studio-load', {}).status_code, 403)

    @mock.patch.object(service, '_returning', return_value=None)
    def test_period_refusals_are_409(self, _):
        create = self.call(TEACHER, 'post', '/api/actions/teacher-period-create', {'name': 'Período', **WINDOW})
        self.assertEqual(create.status_code, 409)
        self.assertEqual(create.json()['message'], 'O período não foi criado. Confirme as datas e evite janelas sobrepostas.')
        with mock.patch.object(service, '_execute', return_value=0) as compensation:
            status = self.call(TEACHER, 'post', '/api/actions/teacher-period-status', {'periodId': PERIOD_ID, 'status': 'CLOSED'})
        self.assertTrue(status.json()['message'].startswith('A transição foi recusada.'))
        compensation.assert_called_once()
        delete = self.call(TEACHER, 'post', '/api/actions/teacher-period-delete', {'periodId': PERIOD_ID})
        self.assertTrue(delete.json()['message'].startswith('O período não foi apagado.'))

    def test_period_success_returns_row(self):
        row = {'id': PERIOD_ID, 'status': 'SCHEDULED'}
        with mock.patch.object(service, '_returning', return_value=row) as returning:
            response = self.call(TEACHER, 'post', '/api/actions/teacher-period-update', {
                'periodId': PERIOD_ID.upper(), 'name': ' Novo  nome ', **WINDOW,
            })
        self.assertEqual(response.json(), row)
        self.assertEqual(returning.call_args.kwargs['name'], 'Novo nome')
        self.assertEqual(returning.call_args.kwargs['periodId'], PERIOD_ID)

    def test_test_mode_flow(self):
        run = {'id': PERIOD_ID, 'status': 'ACTIVE', 'endsAt': '2999-01-01T00:00:00+00:00'}
        with mock.patch.object(service, 'teacher_test_run', return_value=None):
            self.assertIsNone(self.call(TEACHER, 'get', '/api/teacher/test-mode').json()['testRun'])
            self.assertEqual(self.call(TEACHER, 'post', '/api/teacher/test-mode/end', {}).json()['error'], 'test_mode_not_active')
            self.assertEqual(self.call(TEACHER, 'delete', '/api/teacher/test-mode/data').json()['error'], 'end_test_mode_before_cleanup')
        with mock.patch.object(service, 'activate_test_run', return_value=1) as activate, \
                mock.patch.object(service, 'teacher_test_run', return_value=run):
            started = self.call(TEACHER, 'post', '/api/teacher/test-mode/start', {'durationMinutes': '15'})
        self.assertEqual((started.status_code, started.json()['accessPolicy']), (201, 'TEACHER_OWNER_ONLY'))
        self.assertEqual(activate.call_args.args, (TEACHER['uid'], 15))
        with mock.patch.object(service, 'activate_test_run', return_value=0):
            again = self.call(TEACHER, 'post', '/api/teacher/test-mode/start', {})
        self.assertEqual((again.status_code, again.json()['error']), (409, 'test_mode_already_active'))
        bad = self.call(TEACHER, 'post', '/api/teacher/test-mode/start', {'durationMinutes': 500})
        self.assertEqual((bad.status_code, bad.json()['error']), (409, 'operation_refused'))
        with mock.patch.object(service, 'teacher_test_run', return_value=run), \
                mock.patch.object(service, 'end_test_run', return_value=1):
            self.assertEqual(self.call(TEACHER, 'post', '/api/teacher/test-mode/end', {}).status_code, 200)
        ended = {**run, 'status': 'ENDED'}
        with mock.patch.object(service, 'teacher_test_run', return_value=ended), \
                mock.patch.object(service, 'clean_test_run', return_value=1):
            cleaned = self.call(TEACHER, 'delete', '/api/teacher/test-mode/data').json()
        self.assertTrue(cleaned['cleaned'])
        self.assertEqual(self.call(STUDENT, 'get', '/api/teacher/test-mode').status_code, 403)

    def test_workshop_test_session_requires_test_run(self):
        response = self.call(TEACHER, 'post', '/api/teacher/test-mode/workshop/activities/quiz/sessions', {})
        self.assertEqual((response.status_code, response.json()['error']), (409, 'teacher_test_mode_required'))
        invalid = self.call(TEACHER, 'post', '/api/teacher/test-mode/workshop/activities/sessions/abc/submit', {})
        self.assertEqual(invalid.json()['error'], 'invalid_session_id')

    @mock.patch.object(service, 'bank_counts', return_value={'perigo-doce-quiz': 35, 'custo-vicio': 54})
    def test_diagnostics(self, _):
        body = self.call(TEACHER, 'get', '/api/teacher/diagnostics').json()
        self.assertEqual(body['database']['activeItems'], 89)
        self.assertEqual(body['database']['recognizedPeriod']['state'], 'CLOSED')
        self.assertEqual(body['render']['runtime'], 'django')
        self.assertIn('nodeVersion', body['render'])
        self.assertEqual(self.call(STUDENT, 'get', '/api/teacher/diagnostics').status_code, 403)
