"""Fase 3: validações de oficina e rotas.

O SQL das oficinas só roda no PostgreSQL; aqui ele é substituído por dados
fixos. A equivalência com a API Node é conferida por scripts/compare_phase3.py.
"""
from datetime import datetime, timedelta, timezone
from unittest import mock

from django.test import SimpleTestCase

from core.errors import ValidationFailure
from core.services import workshops as workshops_service
from core.validation import (
    normalize_join_code,
    normalize_workshop_event_input,
    normalize_workshop_profile_input,
    normalize_workshop_team_input,
)

from .test_api import STUDENT, TEACHER, ApiTestCase

SOON = (datetime.now(timezone.utc) + timedelta(days=2)).isoformat()
EVENT_ID = '11111111-1111-4111-8111-111111111111'
TEAM_ID = '22222222-2222-4222-8222-222222222222'
PROFILE = {
    'fullName': '  Ana   Lima ', 'preferredName': 'Ana', 'className': '1º A',
    'joinCode': '1234-5678', 'avatarId': 'CAPI_MEDICA',
}


class WorkshopValidationTests(SimpleTestCase):
    def assert_code(self, code, func, *args):
        with self.assertRaises(ValidationFailure) as raised:
            func(*args)
        self.assertEqual(raised.exception.code, code)

    def test_join_code(self):
        self.assertEqual(normalize_join_code(' 1234-5678 '), '12345678')
        self.assert_code('invalid_workshop_join_code', normalize_join_code, '123')
        self.assert_code('invalid_workshop_join_code', normalize_join_code, None)
        # Dígitos não ASCII não contam, como no \d do JavaScript.
        self.assert_code('invalid_workshop_join_code', normalize_join_code, '١٢٣٤٥٦٧٨')

    def test_event_input(self):
        self.assertEqual(
            normalize_workshop_event_input({'name': ' Oficina  X ', 'competitionPeriodId': EVENT_ID}),
            {'name': 'Oficina X', 'competition_period_id': EVENT_ID, 'trail_key': 'ciencia-delas'},
        )
        self.assert_code('invalid_workshop_name', normalize_workshop_event_input, {'name': 'ab'})
        self.assert_code('invalid_period_id', normalize_workshop_event_input, {'name': 'Oficina', 'competitionPeriodId': 'x'})

    def test_team_input(self):
        self.assertEqual(normalize_workshop_team_input({'name': ' Equipe   Ada '}), {'name': 'Equipe Ada'})
        self.assertEqual(len(normalize_workshop_team_input({'name': 'x' * 80})['name']), 60)
        self.assert_code('invalid_workshop_team_name', normalize_workshop_team_input, {'name': 'A'})

    def test_profile_input(self):
        data = normalize_workshop_profile_input(PROFILE)
        self.assertEqual((data['full_name'], data['join_code'], data['avatar_url']), ('Ana Lima', '12345678', None))
        with_photo = normalize_workshop_profile_input({**PROFILE, 'avatarId': None, 'avatarUrl': ' https://x.test/a.png '})
        self.assertEqual(with_photo['avatar_url'], 'https://x.test/a.png')
        cases = [
            ('invalid_workshop_full_name', {'fullName': 'Al'}),
            ('invalid_preferred_name', {'preferredName': 'A'}),
            ('invalid_workshop_class_name', {'className': ' '}),
            ('invalid_avatar', {'avatarId': 'OUTRO'}),
            ('workshop_avatar_required', {'avatarId': None}),
            ('invalid_avatar_url', {'avatarId': None, 'avatarUrl': 'http://x.test/a.png'}),
            ('invalid_workshop_join_code', {'joinCode': '1'}),
        ]
        for code, change in cases:
            with self.subTest(code=code):
                self.assert_code(code, normalize_workshop_profile_input, {**PROFILE, **change})

    def test_join_code_and_url(self):
        self.assertRegex(workshops_service.create_join_code(), r'^[0-9]{8}$')
        with self.settings(CORS_ALLOWED_ORIGINS=['https://site.test/']):
            self.assertEqual(workshops_service.join_url('00000042'), 'https://site.test/completar-perfil?equipe=00000042')
        with self.settings(CORS_ALLOWED_ORIGINS=[]):
            self.assertTrue(workshops_service.join_url('1').startswith('http://localhost:5173/'))

    def test_student_key_replaces_uid(self):
        row = workshops_service._without_uid({'studentUid': 'u1', 'preferredName': 'Ana'})
        self.assertEqual(list(row), ['preferredName', 'key'])
        self.assertEqual(row['key'], workshops_service.student_key('u1'))


CONTEXT = {'eventId': EVENT_ID, 'eventName': 'Oficina', 'teamId': TEAM_ID}
RANKINGS = {'individualRanking': [{'preferredName': 'Ana'}], 'teamRanking': [{'teamName': 'Ada'}]}


class WorkshopRouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(TEACHER, 'Prof Teste')
        from core.models import User
        User.objects.filter(uid=TEACHER['uid']).update(role='TEACHER')

    @mock.patch.object(workshops_service, 'rankings', return_value=RANKINGS)
    @mock.patch.object(workshops_service, 'my_context', return_value=CONTEXT)
    def test_student_context_and_ranking(self, *_):
        self.assertEqual(self.call(STUDENT, 'get', '/api/workshop/context').json(), {'workshop': CONTEXT})
        self.assertEqual(self.call(STUDENT, 'get', '/api/workshop/ranking').json(), {'event': CONTEXT, **RANKINGS})

    @mock.patch.object(workshops_service, 'my_context', return_value=None)
    def test_ranking_requires_membership(self, _):
        response = self.call(STUDENT, 'get', '/api/workshop/ranking')
        self.assertEqual((response.status_code, response.json()['error']), (404, 'workshop_membership_required'))

    @mock.patch.object(workshops_service, 'team_by_join_code', return_value=None)
    def test_team_lookup(self, lookup):
        bad = self.call(STUDENT, 'get', '/api/workshop/team?code=12')
        self.assertEqual(bad.json()['message'], 'Informe um código de equipe com oito dígitos.')
        missing = self.call(STUDENT, 'get', '/api/workshop/team?code=1234-5678')
        self.assertEqual((missing.status_code, missing.json()['error']), (404, 'workshop_team_not_found'))
        lookup.assert_called_with('12345678')

    @mock.patch.object(workshops_service, 'my_context', return_value=CONTEXT)
    @mock.patch.object(workshops_service, 'assign_school_from_workshop', return_value=0)
    @mock.patch.object(workshops_service, 'join_team', return_value=1)
    @mock.patch.object(workshops_service, 'team_by_join_code', return_value={'teamId': TEAM_ID})
    def test_join(self, _lookup, join, assign, _context):
        response = self.call(STUDENT, 'post', '/api/workshop/join', PROFILE)
        self.assertEqual(response.status_code, 201, response.content)
        self.assertEqual(response.json()['workshop'], CONTEXT)
        uid, email, data = join.call_args.args
        self.assertEqual((uid, email, data['full_name']), (STUDENT['uid'], STUDENT['email'], 'Ana Lima'))
        assign.assert_called_once_with(STUDENT['uid'])

    @mock.patch.object(workshops_service, 'join_team', return_value=0)
    @mock.patch.object(workshops_service, 'team_by_join_code', return_value={'teamId': TEAM_ID})
    def test_join_refused(self, *_):
        response = self.call(STUDENT, 'post', '/api/workshop/join', PROFILE)
        self.assertEqual((response.status_code, response.json()['error']), (409, 'workshop_join_refused'))

    def test_teacher_routes_require_teacher_and_valid_ids(self):
        self.assertEqual(self.call(STUDENT, 'get', '/api/teacher/workshops').status_code, 403)
        for method, path in (
            ('get', '/api/teacher/workshops/abc/teams'),
            ('get', '/api/teacher/workshops/abc/ranking'),
            ('get', '/api/teacher/workshops/abc/dashboard'),
        ):
            response = self.call(TEACHER, method, path)
            self.assertEqual((response.status_code, response.json()['error']), (400, 'invalid_workshop_id'), path)
        bad_team = self.call(TEACHER, 'delete', f'/api/teacher/workshops/{EVENT_ID}/teams/abc')
        self.assertEqual(bad_team.json()['error'], 'invalid_workshop_team_id')

    @mock.patch.object(workshops_service, 'create_team', return_value=1)
    def test_create_team(self, create):
        response = self.call(TEACHER, 'post', f'/api/teacher/workshops/{EVENT_ID}/teams', {'name': 'Equipe Ada'})
        self.assertEqual(response.status_code, 201)
        team = response.json()['team']
        self.assertEqual((team['eventId'], team['memberCount'], team['active']), (EVENT_ID, 0, True))
        self.assertTrue(team['joinUrl'].endswith(team['joinCode']))
        self.assertEqual(create.call_args.args[3:], ('Equipe Ada', team['joinCode']))

    @mock.patch.object(workshops_service, 'delete_empty_team', return_value=0)
    def test_delete_refused_has_message(self, _):
        response = self.call(TEACHER, 'delete', f'/api/teacher/workshops/{EVENT_ID}/teams/{TEAM_ID}')
        self.assertEqual(response.status_code, 409)
        self.assertIn('equipes vazias', response.json()['message'])

    @mock.patch.object(workshops_service, 'find_event_by_period', return_value={'id': EVENT_ID})
    @mock.patch.object(workshops_service, 'create_event', return_value=1)
    @mock.patch.object(workshops_service, 'create_workshop_period', return_value={'id': 'p'})
    def test_standalone(self, create_period, create_event, _find):
        response = self.call(TEACHER, 'post', '/api/teacher/workshops/standalone', {
            'name': 'Oficina X', 'endsAt': SOON,
        })
        self.assertEqual(response.status_code, 201, response.content)
        _, period_id, data = create_period.call_args.args
        self.assertEqual(data['status'], 'ACTIVE')
        self.assertEqual(create_event.call_args.args[1], period_id)

    @mock.patch.object(workshops_service, 'create_workshop_period', return_value=None)
    def test_standalone_refused(self, _):
        response = self.call(TEACHER, 'post', '/api/teacher/workshops/standalone', {
            'name': 'Oficina X', 'endsAt': SOON,
        })
        self.assertEqual((response.status_code, response.json()['error']), (409, 'workshop_period_refused'))

    @mock.patch.object(workshops_service, 'teacher_dashboard', return_value=None)
    def test_dashboard_not_found(self, _):
        response = self.call(TEACHER, 'get', f'/api/teacher/workshops/{EVENT_ID}/dashboard')
        self.assertEqual((response.status_code, response.json()['error']), (404, 'workshop_not_found'))
