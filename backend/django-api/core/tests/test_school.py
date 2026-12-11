"""Turmas, ranking por escola em temporadas, painel dos alunos e acesso aos produtos."""
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from django.utils import timezone

from core.models import (
    ActivityAttempt,
    CapiCoinTransaction,
    CompetitionPeriod,
    School,
    SchoolClass,
    SchoolRankingSeason,
    StudentProgress,
    User,
)
from core.services import school as service

from .test_api import ADMIN, ApiTestCase

FORTALEZA = ZoneInfo('America/Fortaleza')
TEACHER = {'uid': 'prof-escola', 'email': 'prof-escola@teste.local'}
OTHER_TEACHER = {'uid': 'prof-outra', 'email': 'prof-outra@teste.local'}


def person(who, name, *, role='STUDENT', school=None, school_class=None, is_test=False):
    return User.objects.create(
        uid=who['uid'], email=who['email'], preferred_name=name, role=role, school=school,
        school_class=school_class, profile_completed=True, class_group='THIRD_DSA' if role == 'STUDENT' else None,
        is_test=is_test,
    )


def coins(user, amount, when, **extra):
    return CapiCoinTransaction.objects.create(
        user_id=user.uid, amount=amount, transaction_type='ACTIVITY_REWARD', reason='teste', created_at=when, **extra,
    )


class SchoolTestCase(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.school = School.objects.create(name='ETE Teste')
        self.other_school = School.objects.create(name='Outra Escola')
        person(ADMIN, 'Admin', role='STUDENT').__class__.objects.filter(uid=ADMIN['uid']).update(is_admin=True)
        person(TEACHER, 'Professora', role='TEACHER', school=self.school)
        person(OTHER_TEACHER, 'Outro Prof', role='TEACHER', school=self.other_school)

    def base(self):
        return f'/api/schools/{self.school.id}'

    def student(self, index, school_class=None, school=None, **kwargs):
        who = {'uid': f'aluno-{index}', 'email': f'aluno-{index}@teste.local'}
        user = person(who, f'Aluno {index}', school=school or self.school, school_class=school_class, **kwargs)
        return who, user


class ClassTests(SchoolTestCase):
    def test_staff_access(self):
        who, _ = self.student(1)
        self.assertEqual(self.call(ADMIN, 'get', f'{self.base()}/classes').status_code, 200)
        self.assertEqual(self.call(TEACHER, 'get', f'{self.base()}/classes').status_code, 200)
        self.assertEqual(self.call(OTHER_TEACHER, 'get', f'{self.base()}/classes').json()['error'],
                         'school_staff_required')
        self.assertEqual(self.call(who, 'get', f'{self.base()}/classes').status_code, 403)
        self.assertEqual(self.call(TEACHER, 'get', '/api/schools/x/classes').status_code, 400)

    def test_create_update_and_join(self):
        created = self.call(TEACHER, 'post', f'{self.base()}/classes', {'name': ' 1º  DS A ', 'grade': '1º ano'})
        self.assertEqual(created.status_code, 201, created.content)
        body = created.json()['class']
        self.assertEqual((body['name'], body['grade'], body['students']), ('1º DS A', '1º ano', 0))
        self.assertEqual(self.call(TEACHER, 'post', f'{self.base()}/classes', {'name': '1º ds a'}).status_code, 409)
        self.assertEqual(self.call(TEACHER, 'post', f'{self.base()}/classes', {'name': 'A'}).json()['error'],
                         'invalid_class_name')

        who, _ = self.student(1)
        joined = self.call(who, 'put', '/api/me/school', {'classId': body['id']})
        self.assertEqual(joined.status_code, 200, joined.content)
        self.assertEqual(joined.json()['classId'], body['id'])
        listed = self.call(TEACHER, 'get', f'{self.base()}/classes').json()['classes']
        self.assertEqual(listed[0]['students'], 1)

        other_class = SchoolClass.objects.create(school=self.other_school, name='Turma X')
        self.assertEqual(self.call(who, 'put', '/api/me/school', {'classId': str(other_class.id)}).status_code, 404)

        hidden = self.call(TEACHER, 'put', f"{self.base()}/classes/{body['id']}", {'active': False})
        self.assertFalse(hidden.json()['class']['active'])
        self.assertEqual(self.call(TEACHER, 'get', f'{self.base()}/classes').json()['classes'], [])
        self.assertEqual(len(self.call(TEACHER, 'get', f'{self.base()}/classes?includeInactive=true')
                             .json()['classes']), 1)

    def test_student_without_school(self):
        who, _ = self.student(2, school=None)
        User.objects.filter(uid=who['uid']).update(school=None)
        self.assertEqual(self.call(who, 'get', '/api/me/school').json()['school'], None)
        self.assertEqual(self.call(who, 'get', '/api/me/school-ranking').json()['error'], 'school_required')


class SeasonWindowTests(SchoolTestCase):
    def test_cadence_windows(self):
        start = datetime(2027, 1, 31, 15, 0, tzinfo=FORTALEZA)
        weekly = service.season_window('WEEKLY', start)
        self.assertEqual((weekly[0], weekly[1]), (datetime(2027, 1, 31, tzinfo=FORTALEZA),
                                                  datetime(2027, 2, 7, tzinfo=FORTALEZA)))
        self.assertEqual(service.season_window('MONTHLY', start)[1], datetime(2027, 2, 28, tzinfo=FORTALEZA))
        self.assertEqual(service.season_window('QUARTERLY', datetime(2027, 2, 1, tzinfo=FORTALEZA))[1],
                         datetime(2027, 5, 1, tzinfo=FORTALEZA))

    def test_create_validation(self):
        url = f'{self.base()}/seasons'
        monthly = self.call(TEACHER, 'post', url, {'cadence': 'MONTHLY', 'startsAt': '2027-02-01'})
        self.assertEqual(monthly.status_code, 201, monthly.content)
        season = monthly.json()['season']
        self.assertEqual((season['name'], season['status'], season['endsAt']),
                         ('Ranking de fevereiro de 2027', 'DRAFT', '2027-03-01T03:00:00.000Z'))
        for body, error in (
            ({'cadence': 'YEARLY', 'startsAt': '2027-02-01'}, 'invalid_cadence'),
            ({'cadence': 'CUSTOM', 'startsAt': '2027-02-01'}, 'season_end_required'),
            ({'cadence': 'CUSTOM', 'startsAt': '2027-02-10', 'endsAt': '2027-02-01'}, 'invalid_season_window'),
            ({'cadence': 'CUSTOM', 'startsAt': '2027-01-01', 'endsAt': '2027-12-01'}, 'season_window_too_long'),
            ({'startsAt': 'ontem'}, 'invalid_season_start'),
            ({'startsAt': '2027-02-01', 'classScoring': 'MAX'}, 'invalid_class_scoring'),
            ({'startsAt': '2027-02-01', 'prizes': [{'position': 0, 'description': 'Medalha'}]}, 'invalid_prizes'),
            ({'startsAt': '2027-02-01', 'prizes': [{'target': 'TEAM', 'position': 1, 'description': 'x y'}]},
             'invalid_prizes'),
        ):
            response = self.call(TEACHER, 'post', url, body)
            self.assertEqual((response.status_code, response.json()['error']), (400, error), body)

    def test_lifecycle_overlap_next_and_delete(self):
        url = f'{self.base()}/seasons'
        prizes = [{'target': 'STUDENT', 'position': 1, 'description': 'Vale-livro'},
                  {'target': 'CLASS', 'position': 1, 'description': 'Passeio da turma'}]
        first = self.call(TEACHER, 'post', url, {'cadence': 'WEEKLY', 'startsAt': '2027-02-01', 'activate': True,
                                                 'prizes': prizes}).json()['season']
        self.assertEqual(first['status'], 'ACTIVE')
        self.assertEqual(first['prizes'][0]['target'], 'CLASS')
        overlap = self.call(TEACHER, 'post', url, {'cadence': 'MONTHLY', 'startsAt': '2027-02-01', 'activate': True})
        self.assertEqual(overlap.json()['error'], 'season_overlap')

        draft = self.call(TEACHER, 'post', url, {'cadence': 'MONTHLY', 'startsAt': '2027-02-01'}).json()['season']
        self.assertEqual(self.call(TEACHER, 'post', f"{url}/{draft['id']}/status", {'status': 'ACTIVE'})
                         .json()['error'], 'season_overlap')
        self.assertEqual(self.call(TEACHER, 'delete', f"{url}/{draft['id']}").json(), {'deleted': True})

        following = self.call(TEACHER, 'post', f"{url}/{first['id']}/next").json()['season']
        self.assertEqual((following['startsAt'], following['endsAt'], following['status'], len(following['prizes'])),
                         (first['endsAt'], '2027-02-15T03:00:00.000Z', 'DRAFT', 2))

        closed = self.call(TEACHER, 'post', f"{url}/{first['id']}/status", {'status': 'CLOSED'}).json()['season']
        self.assertEqual(closed['status'], 'CLOSED')
        self.assertEqual(self.call(TEACHER, 'put', f"{url}/{first['id']}", {'name': 'Novo nome'}).status_code, 409)
        self.assertEqual(self.call(TEACHER, 'delete', f"{url}/{first['id']}").json()['error'], 'season_not_draft')

        renamed = self.call(TEACHER, 'put', f"{url}/{following['id']}", {'name': 'Semana do dinheiro'})
        self.assertEqual(renamed.json()['season']['name'], 'Semana do dinheiro')
        self.assertEqual(self.call(OTHER_TEACHER, 'get', url).status_code, 403)
        self.assertEqual(len(self.call(TEACHER, 'get', url).json()['seasons']), 2)


class RankingTests(SchoolTestCase):
    def setUp(self):
        super().setUp()
        now = timezone.now()
        self.class_a = SchoolClass.objects.create(school=self.school, name='Turma A')
        self.class_b = SchoolClass.objects.create(school=self.school, name='Turma B')
        self.season = SchoolRankingSeason.objects.create(
            school=self.school, name='Agora', cadence='CUSTOM', status='ACTIVE',
            starts_at=now - timedelta(days=2), ends_at=now + timedelta(days=2),
            prizes=[{'target': 'STUDENT', 'position': 1, 'description': 'Medalha'}],
        )
        inside = now - timedelta(days=1)
        self.ana_who, ana = self.student('ana', self.class_a)
        self.bia_who, bia = self.student('bia', self.class_a)
        self.caio_who, caio = self.student('caio', self.class_b)
        _, tester = self.student('teste', self.class_b, is_test=True)
        _, outsider = self.student('fora', school=self.other_school)
        workshop = CompetitionPeriod.objects.create(name='Oficina', scope='WORKSHOP', starts_at=now, ends_at=now)
        coins(ana, 100, inside)
        coins(ana, 50, now - timedelta(days=5))            # antes da temporada
        coins(ana, -30, inside)                             # gasto não conta
        coins(bia, 0 + 10, inside)
        coins(caio, 90, inside)
        coins(caio, 500, inside, competition_period=workshop)  # oficina fica fora
        coins(caio, 40, inside, is_test=True)               # teste fica fora
        coins(tester, 999, inside)
        coins(outsider, 999, inside)

    def test_student_view(self):
        body = self.call(self.caio_who, 'get', '/api/me/school-ranking').json()
        self.assertEqual(body['season']['id'], str(self.season.id))
        self.assertTrue(body['season']['isOpen'])
        self.assertEqual([(row['position'], row['preferredName'], row['totalPoints'])
                          for row in body['individualRanking']],
                         [(1, 'Aluno ana', 100), (2, 'Aluno caio', 90), (3, 'Aluno bia', 10)])
        self.assertNotIn('uid', body['individualRanking'][0])
        self.assertEqual(body['me']['position'], 2)
        self.assertEqual([(row['className'], row['totalPoints'], row['registeredStudents'], row['position'])
                          for row in body['classRanking']],
                         [('Turma A', 110, 2, 1), ('Turma B', 90, 1, 2)])

    def test_average_scoring_and_close_snapshot(self):
        self.season.class_scoring = 'AVERAGE'
        self.season.save()
        url = f'{self.base()}/seasons/{self.season.id}'
        staff = self.call(TEACHER, 'get', f'{url}/ranking').json()
        self.assertEqual([(row['className'], row['score']) for row in staff['classRanking']],
                         [('Turma B', 90.0), ('Turma A', 55.0)])
        self.assertEqual(staff['individualRanking'][0]['uid'], 'aluno-ana')

        self.call(TEACHER, 'post', f'{url}/status', {'status': 'CLOSED'})
        coins(User.objects.get(uid='aluno-bia'), 1000, timezone.now() - timedelta(hours=1))
        frozen = self.call(TEACHER, 'get', f'{url}/ranking').json()
        self.assertEqual(frozen['individualRanking'][0]['preferredName'], 'Aluno ana')
        idle = self.call(self.ana_who, 'get', '/api/me/school-ranking').json()
        self.assertIsNone(idle['season'])
        self.assertEqual(idle['lastSeason']['id'], str(self.season.id))

    def test_students_overview(self):
        StudentProgress.objects.create(user_id='aluno-ana', phase_number=1, status='COMPLETED', attempts=2,
                                       correct_answers=4)
        body = self.call(TEACHER, 'get', f'{self.base()}/students').json()
        self.assertEqual(body['season']['id'], str(self.season.id))
        rows = {row['uid']: row for row in body['students']}
        self.assertNotIn('aluno-teste', rows)
        self.assertEqual((rows['aluno-ana']['phasesCompleted'], rows['aluno-ana']['seasonPoints'],
                          rows['aluno-ana']['className']), (1, 100, 'Turma A'))
        self.assertIsNotNone(rows['aluno-caio']['lastActivityAt'])
        only_b = self.call(TEACHER, 'get', f'{self.base()}/students?classId={self.class_b.id}').json()
        self.assertEqual([row['uid'] for row in only_b['students']], ['aluno-caio'])
        self.assertEqual(self.call(self.ana_who, 'get', f'{self.base()}/students').status_code, 403)

    def test_analytics(self):
        now = timezone.now()
        for index, (uid, passed, correct, wrong, when) in enumerate((
            ('aluno-ana', True, 4, 1, now - timedelta(hours=2)),
            ('aluno-caio', False, 1, 4, now - timedelta(hours=1)),
            ('aluno-caio', True, 5, 0, now - timedelta(days=40)),
            ('aluno-teste', True, 5, 0, now),
        )):
            ActivityAttempt.objects.create(
                user_id=uid, activity_id='perigo-doce-quiz', phase_number=1, score=correct * 20,
                correct_answers=correct, wrong_answers=wrong, passed=passed, first_completion=passed,
                created_at=when, is_test=uid == 'aluno-teste',
            )
        StudentProgress.objects.create(user_id='aluno-ana', phase_number=1, status='COMPLETED')
        StudentProgress.objects.create(user_id='aluno-caio', phase_number=0, status='COMPLETED')
        body = self.call(TEACHER, 'get', f'{self.base()}/analytics?days=30').json()
        current, previous = body['kpis']['current'], body['kpis']['previous']
        self.assertEqual((current['attempts'], current['passedAttempts'], current['accuracy']), (2, 1, 50.0))
        self.assertEqual(current['points'], 250)       # 100 + 50 + 10 + 90; oficina, teste e gasto fora
        self.assertEqual(current['activeStudents'], 3)
        self.assertEqual((previous['attempts'], previous['points']), (1, 0))
        self.assertEqual(len(body['series']['current']), 30)
        self.assertEqual(len(body['heatmap']), 182)
        self.assertEqual([step['value'] for step in body['funnel']], [3, 3, 2, 1, 0])
        self.assertEqual(body['classes'][0]['className'], 'Turma A')
        self.assertEqual([row['preferredName'] for row in body['recent']], ['Aluno caio', 'Aluno ana', 'Aluno caio'])
        only_b = self.call(TEACHER, 'get', f'{self.base()}/analytics?days=7&classId={self.class_b.id}').json()
        self.assertEqual((only_b['kpis']['current']['attempts'], len(only_b['series']['current'])), (1, 7))
        self.assertEqual(self.call(TEACHER, 'get', f'{self.base()}/analytics?days=12').json()['error'], 'invalid_range')
        self.assertEqual(self.call(OTHER_TEACHER, 'get', f'{self.base()}/analytics').status_code, 403)


class EntitlementTests(SchoolTestCase):
    def test_game_access_by_school_or_person(self):
        who, _ = self.student(9)
        self.assertEqual(self.call(who, 'get', '/api/me/access').json(),
                         {'system': True, 'game': False, 'entitlements': []})
        self.assertEqual(self.call(TEACHER, 'post', '/api/admin/entitlements', {}).status_code, 403)
        bad = self.call(ADMIN, 'post', '/api/admin/entitlements', {'product': 'GAME'})
        self.assertEqual(bad.json()['error'], 'entitlement_owner_required')
        granted = self.call(ADMIN, 'post', '/api/admin/entitlements',
                            {'product': 'GAME', 'schoolId': str(self.school.id), 'plan': 'piloto-2027'})
        self.assertEqual(granted.status_code, 201, granted.content)
        self.assertTrue(self.call(who, 'get', '/api/me/access').json()['game'])
        entitlement_id = granted.json()['entitlement']['id']
        self.call(ADMIN, 'post', f'/api/admin/entitlements/{entitlement_id}/end')
        self.assertFalse(self.call(who, 'get', '/api/me/access').json()['game'])
        self.call(ADMIN, 'post', '/api/admin/entitlements', {'product': 'GAME', 'userUid': who['uid']})
        self.assertTrue(self.call(who, 'get', '/api/me/access').json()['game'])
        self.assertEqual(len(self.call(ADMIN, 'get', '/api/admin/entitlements').json()['entitlements']), 2)
