"""Fluxo admin/escolas pela API Django, equivalente a scripts/test-admin-workshop-flow.mjs."""
from datetime import timedelta

from django.core.cache import cache
from django.test import TestCase
from django.utils import timezone
from rest_framework.test import APIClient

from core.models import CompetitionPeriod, User, WorkshopEvent, WorkshopMembership, WorkshopTeam

ADMIN = {'uid': 'admin-1', 'email': 'admin@teste.local'}
TEACHER = {'uid': 'prof-1', 'email': 'prof@teste.local'}
INVITED = {'uid': 'convidado-1', 'email': 'convidado@teste.local'}
STUDENT = {'uid': 'aluno-1', 'email': 'aluno@teste.local'}


class ApiTestCase(TestCase):
    def setUp(self):
        cache.clear()

    def call(self, who, method, path, body=None):
        client = APIClient()
        headers = {'HTTP_X_TEST_UID': who['uid'], 'HTTP_X_TEST_EMAIL': who['email']}
        return getattr(client, method)(path, body, format='json', **headers)

    def complete_profile(self, who, name):
        response = self.call(who, 'put', '/api/me/profile', {
            'preferredName': name, 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_CIENTISTA',
        })
        self.assertEqual(response.status_code, 200, response.content)
        return response.json()['profile']


class PublicEndpointTests(ApiTestCase):
    def test_healthz_is_public(self):
        response = APIClient().get('/healthz')
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()['ok'])
        self.assertIn('X-Request-Id', response)

    def test_protected_route_requires_token(self):
        response = APIClient().get('/api/me/profile')
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json()['error'], 'missing_id_token')


class ProfileTests(ApiTestCase):
    def test_missing_profile_is_null(self):
        response = self.call(STUDENT, 'get', '/api/me/profile')
        self.assertEqual(response.status_code, 200)
        self.assertIsNone(response.json()['profile'])

    def test_invalid_profile_is_rejected(self):
        response = self.call(STUDENT, 'put', '/api/me/profile', {'preferredName': 'A', 'classGroup': 'THIRD_DSA'})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json()['error'], 'invalid_preferred_name')

    def test_env_lists_grant_roles(self):
        self.assertTrue(self.complete_profile(ADMIN, 'Admin')['isAdmin'])
        teacher = self.complete_profile({'uid': 'env-t', 'email': 'env-teacher@teste.local'}, 'Prof Env')
        self.assertEqual(teacher['role'], 'TEACHER')
        student = self.complete_profile(STUDENT, 'Aluna')
        self.assertEqual(student['role'], 'STUDENT')
        self.assertFalse(student['isAdmin'])


class AdminFlowTests(ApiTestCase):
    def test_full_admin_flow(self):
        self.complete_profile(ADMIN, 'Admin Teste')
        self.complete_profile(TEACHER, 'Prof Teste')

        denied = self.call(TEACHER, 'get', '/api/admin/overview')
        self.assertEqual(denied.status_code, 403)
        self.assertEqual(denied.json()['error'], 'admin_required')

        school = self.call(ADMIN, 'post', '/api/admin/schools', {'name': 'Escola Teste', 'city': 'Fortaleza', 'state': 'ce'})
        self.assertEqual(school.status_code, 201, school.content)
        school_id = school.json()['school']['id']
        self.assertEqual(school.json()['school']['state'], 'CE')

        duplicate = self.call(ADMIN, 'post', '/api/admin/schools', {'name': 'Escola Teste'})
        self.assertEqual(duplicate.status_code, 409)

        bad = self.call(ADMIN, 'post', '/api/admin/schools', {'name': 'Es'})
        self.assertEqual(bad.status_code, 400)
        self.assertEqual(bad.json()['message'], 'O nome da escola deve ter pelo menos 3 caracteres.')

        promoted = self.call(ADMIN, 'post', '/api/admin/teachers', {'email': TEACHER['email'], 'schoolId': school_id})
        self.assertEqual(promoted.status_code, 201, promoted.content)
        self.assertEqual(promoted.json()['status'], 'PROMOTED')
        self.assertEqual(User.objects.get(uid=TEACHER['uid']).role, 'TEACHER')

        invited = self.call(ADMIN, 'post', '/api/admin/teachers', {'email': INVITED['email'], 'schoolId': school_id})
        self.assertEqual(invited.json()['status'], 'INVITED')

        # Oficina criada pelo professor (a rota de criação ainda está no Node).
        now = timezone.now()
        period = CompetitionPeriod.objects.create(
            name='Oficina', scope='WORKSHOP', status='ACTIVE',
            starts_at=now - timedelta(minutes=1), ends_at=now + timedelta(hours=2),
        )
        event = WorkshopEvent.objects.create(
            name='Oficina Teste', status='ACTIVE', competition_period=period,
            school_id=school_id, created_by_id=TEACHER['uid'],
        )
        team = WorkshopTeam.objects.create(event=event, name='Equipe Ada', join_code='12345678', created_by_id=TEACHER['uid'])
        self.complete_profile(STUDENT, 'Aluna')
        WorkshopMembership.objects.create(
            event=event, team=team, user_id=STUDENT['uid'], full_name='Aluna Teste', class_name='2º A',
        )

        invited_profile = self.complete_profile(INVITED, 'Convidado')
        self.assertEqual(invited_profile['role'], 'TEACHER')
        self.assertEqual(invited_profile['schoolId'], school_id)

        overview = self.call(ADMIN, 'get', '/api/admin/overview')
        self.assertEqual(overview.status_code, 200, overview.content)
        payload = overview.json()
        node = next(item for item in payload['tree']['schools'] if item['id'] == school_id)
        teacher_node = next(item for item in node['teachers'] if item['uid'] == TEACHER['uid'])
        self.assertEqual([d['uid'] for d in teacher_node['dependents']], [STUDENT['uid']])
        self.assertEqual(teacher_node['workshops'][0]['participantCount'], 1)
        self.assertTrue(any(item['uid'] == INVITED['uid'] for item in node['teachers']))
        student_row = next(item for item in payload['users'] if item['uid'] == STUDENT['uid'])
        self.assertIsNone(student_row['email'], 'e-mail de aluno não sai da API')
        self.assertEqual(student_row['workshopTeam'], 'Equipe Ada')

        moved = self.call(ADMIN, 'put', f"/api/admin/users/{STUDENT['uid']}/school", {'schoolId': school_id})
        self.assertEqual(moved.status_code, 200)
        self.assertEqual(moved.json()['user']['schoolId'], school_id)

        cleared = self.call(ADMIN, 'put', f"/api/admin/users/{STUDENT['uid']}/school", {'schoolId': None})
        self.assertIsNone(cleared.json()['user']['schoolId'])

        self_revoke = self.call(ADMIN, 'delete', f"/api/admin/teachers/{ADMIN['uid']}")
        self.assertEqual(self_revoke.status_code, 400)

        revoke = self.call(ADMIN, 'delete', f"/api/admin/teachers/{INVITED['uid']}")
        self.assertEqual(revoke.status_code, 200, revoke.content)
        self.assertEqual(User.objects.get(uid=INVITED['uid']).role, 'STUDENT')
        again = self.call(ADMIN, 'delete', f"/api/admin/teachers/{INVITED['uid']}")
        self.assertEqual(again.status_code, 404)

        updated = self.call(ADMIN, 'put', f'/api/admin/schools/{school_id}', {'name': 'Escola Renomeada', 'active': False})
        self.assertEqual(updated.status_code, 200)
        self.assertFalse(updated.json()['school']['active'])

        inactive = self.call(ADMIN, 'post', '/api/admin/teachers', {'email': 'novo@teste.local', 'schoolId': school_id})
        self.assertEqual(inactive.status_code, 404)

    def test_pending_invite_can_be_deleted_once(self):
        self.complete_profile(ADMIN, 'Admin')
        school_id = self.call(ADMIN, 'post', '/api/admin/schools', {'name': 'Escola Convites'}).json()['school']['id']
        invite = self.call(ADMIN, 'post', '/api/admin/teachers', {'email': 'pendente@teste.local', 'schoolId': school_id})
        invite_id = invite.json()['invite']['id']
        self.assertEqual(self.call(ADMIN, 'delete', f'/api/admin/invites/{invite_id}').status_code, 200)
        self.assertEqual(self.call(ADMIN, 'delete', f'/api/admin/invites/{invite_id}').status_code, 404)
        self.assertEqual(self.call(ADMIN, 'delete', '/api/admin/invites/nao-uuid').status_code, 400)
