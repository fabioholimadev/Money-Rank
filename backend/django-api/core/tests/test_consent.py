"""Termo de consentimento (LGPD)."""
from django.test import override_settings
from django.conf import settings

from core.models import ConsentRecord, School, User

from .test_api import ApiTestCase

STUDENT = {'uid': 'aluno-termo', 'email': 'aluno-termo@teste.local'}
TEACHER = {'uid': 'prof-termo', 'email': 'prof-termo@teste.local'}
VALID = {
    'guardianName': 'Maria da Silva', 'guardianRelationship': 'Mãe',
    'guardianConsent': True, 'studentAssent': True, 'researchUse': True,
}


def required(value=True):
    return override_settings(MONEYRANK={**settings.MONEYRANK, 'CONSENT_REQUIRED': value})


class ConsentTests(ApiTestCase):
    def test_status_before_and_after_accept(self):
        self.complete_profile(STUDENT, 'Ana')
        with required():
            status = self.call(STUDENT, 'get', '/api/me/consent').json()
            self.assertTrue(status['required'])
            self.assertFalse(status['accepted'])
            response = self.call(STUDENT, 'post', '/api/me/consent', VALID)
            self.assertEqual(response.status_code, 201, response.content)
            self.assertTrue(response.json()['accepted'])
            self.assertEqual(response.json()['record']['guardianName'], 'Maria da Silva')
            self.assertTrue(self.call(STUDENT, 'get', '/api/me/consent').json()['accepted'])

    def test_off_by_default(self):
        self.complete_profile(STUDENT, 'Ana')
        self.assertFalse(self.call(STUDENT, 'get', '/api/me/consent').json()['required'])

    def test_requires_both_confirmations_and_guardian(self):
        self.complete_profile(STUDENT, 'Ana')
        response = self.call(STUDENT, 'post', '/api/me/consent', {**VALID, 'studentAssent': False})
        self.assertEqual(response.json()['error'], 'consent_confirmation_required')
        response = self.call(STUDENT, 'post', '/api/me/consent', {**VALID, 'guardianName': 'A'})
        self.assertEqual(response.json()['error'], 'invalid_guardian_name')
        self.assertFalse(ConsentRecord.objects.exists())

    def test_accept_is_idempotent_and_revocable(self):
        self.complete_profile(STUDENT, 'Ana')
        self.call(STUDENT, 'post', '/api/me/consent', VALID)
        self.call(STUDENT, 'post', '/api/me/consent', VALID)
        self.assertEqual(ConsentRecord.objects.count(), 1)
        response = self.call(STUDENT, 'post', '/api/me/consent/revoke')
        self.assertEqual(response.json()['revoked'], 1)
        self.assertFalse(response.json()['accepted'])
        self.assertIsNotNone(ConsentRecord.objects.get().revoked_at)

    def test_outdated_term_version_is_rejected(self):
        self.complete_profile(STUDENT, 'Ana')
        response = self.call(STUDENT, 'post', '/api/me/consent', {**VALID, 'termVersion': 'velha'})
        self.assertEqual(response.status_code, 409)

    def test_teacher_panel_shows_consent(self):
        school = School.objects.create(name='ETE Termo')
        User.objects.create(uid=TEACHER['uid'], email=TEACHER['email'], preferred_name='Prof', role='TEACHER',
                            school=school, profile_completed=True)
        self.complete_profile(STUDENT, 'Ana')
        User.objects.filter(uid=STUDENT['uid']).update(school=school)
        self.call(STUDENT, 'post', '/api/me/consent', VALID)
        rows = self.call(TEACHER, 'get', f'/api/schools/{school.id}/students').json()['students']
        self.assertTrue(rows[0]['consentAccepted'])
