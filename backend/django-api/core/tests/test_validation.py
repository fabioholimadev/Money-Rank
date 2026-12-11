from datetime import datetime, timedelta, timezone

from django.test import SimpleTestCase

from core.errors import ValidationFailure
from core.services.admin import build_admin_tree
from core.validation import (
    normalize_optional_school_id,
    normalize_profile_input,
    normalize_school_input,
    normalize_standalone_workshop_input,
    normalize_teacher_assignment,
)

SCHOOL_ID = '11111111-2222-4333-8444-555555555555'


class SchoolInputTests(SimpleTestCase):
    def test_normalizes_name_city_and_state(self):
        self.assertEqual(
            normalize_school_input({'name': '  EEEP   Modelo ', 'city': ' Fortaleza ', 'state': 'ce'}),
            {'name': 'EEEP Modelo', 'city': 'Fortaleza', 'state': 'CE'},
        )

    def test_rejects_short_name_and_unknown_state(self):
        with self.assertRaisesMessage(ValidationFailure, 'invalid_school_name'):
            normalize_school_input({'name': 'AB'})
        with self.assertRaisesMessage(ValidationFailure, 'invalid_school_state'):
            normalize_school_input({'name': 'Escola', 'state': 'XX'})

    def test_active_flag_only_when_required(self):
        self.assertNotIn('active', normalize_school_input({'name': 'Escola'}))
        self.assertFalse(normalize_school_input({'name': 'Escola', 'active': False}, require_active=True)['active'])


class TeacherAssignmentTests(SimpleTestCase):
    def test_lowercases_email_and_validates_school(self):
        self.assertEqual(
            normalize_teacher_assignment({'email': ' Prof@Escola.BR ', 'schoolId': SCHOOL_ID}),
            {'email': 'prof@escola.br', 'school_id': SCHOOL_ID},
        )
        with self.assertRaisesMessage(ValidationFailure, 'invalid_email'):
            normalize_teacher_assignment({'email': 'sem-arroba', 'schoolId': SCHOOL_ID})
        with self.assertRaisesMessage(ValidationFailure, 'invalid_school_id'):
            normalize_teacher_assignment({'email': 'a@b.co', 'schoolId': '123'})

    def test_optional_school_id(self):
        self.assertIsNone(normalize_optional_school_id(''))
        self.assertIsNone(normalize_optional_school_id(None))
        self.assertEqual(normalize_optional_school_id(SCHOOL_ID.upper()), SCHOOL_ID)


class StandaloneWorkshopTests(SimpleTestCase):
    now = datetime(2026, 11, 28, 12, 0, tzinfo=timezone.utc)

    def test_start_now_is_active_from_one_minute_ago(self):
        result = normalize_standalone_workshop_input(
            {'name': 'Oficina', 'endsAt': '2026-11-28T15:00:00Z'}, self.now,
        )
        self.assertEqual(result['status'], 'ACTIVE')
        self.assertEqual(result['starts_at'], self.now - timedelta(minutes=1))

    def test_future_start_is_scheduled(self):
        result = normalize_standalone_workshop_input(
            {'name': 'Oficina', 'startNow': False,
             'startsAt': '2026-12-01T12:00:00Z', 'endsAt': '2026-12-01T15:00:00Z'},
            self.now,
        )
        self.assertEqual(result['status'], 'SCHEDULED')

    def test_window_rules(self):
        cases = [
            ({'name': 'Oficina', 'endsAt': 'x'}, 'invalid_workshop_end'),
            ({'name': 'Oficina', 'startNow': False, 'startsAt': '2026-12-02T00:00:00Z',
              'endsAt': '2026-12-01T00:00:00Z'}, 'invalid_workshop_window'),
            ({'name': 'Oficina', 'startNow': False, 'startsAt': '2026-11-01T00:00:00Z',
              'endsAt': '2026-11-02T00:00:00Z'}, 'workshop_window_in_past'),
            ({'name': 'Oficina', 'endsAt': '2027-06-01T00:00:00Z'}, 'workshop_window_too_long'),
        ]
        for payload, code in cases:
            with self.subTest(code=code), self.assertRaisesMessage(ValidationFailure, code):
                normalize_standalone_workshop_input(payload, self.now)


class ProfileInputTests(SimpleTestCase):
    def test_avatar_wins_over_photo(self):
        result = normalize_profile_input({
            'preferredName': ' Ana  Clara ', 'classGroup': 'THIRD_DSA',
            'avatarId': 'CAPI_MEDICA', 'avatarUrl': 'https://x/y.png',
        })
        self.assertEqual(result['preferred_name'], 'Ana Clara')
        self.assertIsNone(result['avatar_url'])

    def test_rejects_http_photo_and_bad_class(self):
        with self.assertRaisesMessage(ValidationFailure, 'invalid_avatar_url'):
            normalize_profile_input({'preferredName': 'Ana', 'classGroup': 'THIRD_DSA', 'avatarUrl': 'http://x'})
        with self.assertRaisesMessage(ValidationFailure, 'invalid_class_group'):
            normalize_profile_input({'preferredName': 'Ana', 'classGroup': '3DSA'})


class AdminTreeTests(SimpleTestCase):
    def test_groups_dependents_by_workshop_teacher(self):
        tree = build_admin_tree(
            schools=[{'id': 's1', 'name': 'Escola', 'active': True}],
            users=[
                {'uid': 't1', 'role': 'TEACHER', 'schoolId': 's1', 'preferredName': 'Prof'},
                {'uid': 't2', 'role': 'TEACHER', 'schoolId': None, 'preferredName': 'Solto'},
                {'uid': 'a1', 'role': 'STUDENT', 'schoolId': None, 'workshopTeacherUid': 't1'},
                {'uid': 'a2', 'role': 'STUDENT', 'schoolId': 's1'},
                {'uid': 'a3', 'role': 'STUDENT', 'schoolId': None},
            ],
            invites=[{'id': 'i1', 'schoolId': 's1', 'acceptedAt': None}],
            workshops=[{'id': 'w1', 'createdByUid': 't1', 'schoolId': 's1'}, {'id': 'w2', 'schoolId': None}],
        )
        school = tree['schools'][0]
        self.assertEqual([d['uid'] for d in school['teachers'][0]['dependents']], ['a1'])
        self.assertEqual([s['uid'] for s in school['unassignedStudents']], ['a2'])
        self.assertEqual(len(school['pendingInvites']), 1)
        self.assertEqual([t['uid'] for t in tree['teachersWithoutSchool']], ['t2'])
        self.assertEqual([s['uid'] for s in tree['studentsWithoutSchool']], ['a3'])
        self.assertEqual([w['id'] for w in tree['workshopsWithoutSchool']], ['w2'])
        self.assertEqual(tree['totals']['pendingInvites'], 1)
