"""Fase 4: rotas de atividades, trilha e extrato.

O motor em si é conferido por test_engine_golden.py. Aqui o SQL bruto
(sorteio já visto, pontuação, recompensa e trilha) é substituído por dublês;
as leituras e a criação de sessão rodam pelo ORM no SQLite. A equivalência
com a API Node no banco real é conferida por scripts/compare_phase4.py.
"""
import copy
import json
from datetime import timedelta
from pathlib import Path
from unittest import mock

from django.test import SimpleTestCase
from django.utils import timezone

from core.engine import js
from core.models import ActivityAttempt, ActivitySession, CapiCoinTransaction, StudentProgress, User
from core.services import activities as service
from core.services import workshops as workshops_service
from core.views_activities import is_workshop_competition_open

from .test_api import STUDENT, ApiTestCase

GOLDEN = json.loads((Path(__file__).parent / 'fixtures' / 'engine_golden.json').read_text(encoding='utf-8'))
BANK_1 = GOLDEN['banks']['1']


class JsSemanticsTests(SimpleTestCase):
    def test_round_and_numbers(self):
        self.assertEqual([js.js_round(v) for v in (0.5, 1.5, 2.5, -0.5, 66.66)], [1, 2, 3, 0, 67])
        self.assertEqual(js.js_number(' 2 '), 2)
        self.assertEqual(js.js_number(''), 0)
        self.assertEqual(js.js_number(None), 0)
        self.assertEqual(js.js_number(True), 1)
        self.assertNotEqual(js.js_number('1_000'), js.js_number('1_000'))  # NaN
        self.assertEqual(js.js_number('0x10'), 16)
        self.assertFalse(js.js_is_integer(True))
        self.assertTrue(js.js_is_integer(2.0))

    def test_strings_and_truthiness(self):
        self.assertEqual([js.js_string(v) for v in (None, True, 3.0, 1.5, [1, None], {})],
                         ['null', 'true', '3', '1.5', '1,', '[object Object]'])
        self.assertTrue(js.truthy([]))
        self.assertTrue(js.truthy({}))
        self.assertFalse(js.truthy(0))
        self.assertFalse(js.truthy(''))
        self.assertEqual(js.clean({'a': js.UNDEFINED, 'b': [js.UNDEFINED], 'c': None}), {'b': [None], 'c': None})

    def test_workshop_window(self):
        now = timezone.now()
        context = {
            'eventStatus': 'ACTIVE', 'periodStatus': 'scheduled',
            'startsAt': (now - timedelta(minutes=1)).isoformat(), 'endsAt': (now + timedelta(minutes=1)).isoformat(),
        }
        self.assertTrue(is_workshop_competition_open(context, now))
        self.assertFalse(is_workshop_competition_open({**context, 'eventStatus': 'DRAFT'}, now))
        self.assertFalse(is_workshop_competition_open({**context, 'periodStatus': 'PAUSED'}, now))
        self.assertFalse(is_workshop_competition_open(None, now))


class ActivityRouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(STUDENT, 'Aluna')

    def start(self, body):
        with mock.patch.object(service, 'active_items', return_value=copy.deepcopy(BANK_1)), \
                mock.patch.object(service, 'seen_item_ids', return_value=[]):
            return self.call(STUDENT, 'post', '/api/activity/sessions/start', body)

    def test_start_creates_session_without_answer_key_in_response(self):
        response = self.start({'phaseNumber': '1'})
        self.assertEqual(response.status_code, 201, response.content)
        body = response.json()
        self.assertEqual((body['phaseNumber'], body['activityId'], body['testMode'], body['expiresAt']),
                         (1, 'perigo-doce-quiz', False, None))
        self.assertEqual(len(body['questions']), 5)
        self.assertNotIn('correctOptionId', json.dumps(body))
        session = ActivitySession.objects.get(pk=body['sessionId'])
        self.assertEqual(session.user_id, STUDENT['uid'])
        self.assertEqual(session.answer_key['runtime']['accessSource'], 'STANDARD_ACTIVITY')
        self.assertEqual(session.expires_at.year, 9999)

    def test_start_rejects_invalid_phase(self):
        for body in ({'phaseNumber': 5}, {'phaseNumber': 1.5}, {}, []):
            response = self.start(body)
            self.assertEqual((response.status_code, response.json()['error']), (400, 'invalid_phase'), body)

    def test_engine_refusal_is_409_and_other_errors_500(self):
        with mock.patch.object(service, 'active_items', return_value=copy.deepcopy(GOLDEN['banks']['2'])), \
                mock.patch.object(service, 'seen_item_ids', return_value=[]):
            refused = self.call(STUDENT, 'post', '/api/activity/sessions/start', {'phaseNumber': 2, 'variantId': 'x'})
        self.assertEqual(refused.status_code, 409)
        self.assertEqual(refused.json(), {**refused.json(), 'error': 'operation_refused', 'message': 'O personagem escolhido não existe.'})
        session_id = self.start({'phaseNumber': 1}).json()['sessionId']
        failed = self.call(STUDENT, 'post', f'/api/activity/sessions/{session_id}/submit', {'answers': []})
        self.assertEqual((failed.status_code, failed.json()['error']), (500, 'internal_error'))

    def test_submit_records_and_replays(self):
        session_id = self.start({'phaseNumber': 1}).json()['sessionId']
        key = ActivitySession.objects.get(pk=session_id).answer_key
        answers = [{'questionId': item['itemId'], 'optionId': item['correctOptionId']} for item in key['items']]

        def fake_run(name, **values):
            if name == 'COMPLETE_MY_CURRENT_PHASE_AFFECTED_ROWS':
                ActivityAttempt.objects.create(
                    id=values['attemptId'], user_id=values['studentUid'], activity_id=values['activityId'],
                    activity_session_id=values['sessionId'], phase_number=values['phaseNumber'], score=values['score'],
                    correct_answers=values['correctAnswers'], wrong_answers=values['wrongAnswers'], passed=True,
                    first_completion=True, reward_amount=25,
                )
            return 1

        with mock.patch.object(service, 'run', side_effect=fake_run) as run:
            response = self.call(STUDENT, 'post', f'/api/activity/sessions/{session_id}/submit', {'answers': answers})
        self.assertEqual(response.status_code, 200, response.content)
        body = response.json()
        self.assertEqual((body['score'], body['passed'], body['officialRewardGranted'], body['idempotentReplay']),
                         (100, True, True, False))
        self.assertEqual([call.args[0] for call in run.call_args_list],
                         ['COMPLETE_MY_CURRENT_PHASE_AFFECTED_ROWS', 'MARK_AUTHORITATIVE_ACTIVITY_SESSION_SUBMITTED_AFFECTED_ROWS'])
        replay = self.call(STUDENT, 'post', f'/api/activity/sessions/{session_id}/submit', {'answers': []}).json()
        self.assertTrue(replay['idempotentReplay'])
        self.assertEqual(replay['user'], {'capiCoins': 0, 'currentStreak': 0})

    def test_failed_attempt_uses_register(self):
        session_id = self.start({'phaseNumber': 1}).json()['sessionId']
        key = ActivitySession.objects.get(pk=session_id).answer_key
        answers = [{'questionId': item['itemId'], 'optionId': 'Z'} for item in key['items']]
        with mock.patch.object(service, 'run', return_value=1) as run:
            body = self.call(STUDENT, 'post', f'/api/activity/sessions/{session_id}/submit', {'answers': answers}).json()
        self.assertFalse(body['passed'])
        self.assertEqual(run.call_args_list[0].args[0], 'REGISTER_MY_CURRENT_PHASE_ATTEMPT_AFFECTED_ROWS')
        self.assertFalse(body['officialRewardGranted'])

    def test_other_student_session_is_not_found(self):
        session_id = self.start({'phaseNumber': 1}).json()['sessionId']
        other = {'uid': 'outro', 'email': 'outro@teste.local'}
        self.complete_profile(other, 'Outra')
        self.assertEqual(self.call(other, 'post', f'/api/activity/sessions/{session_id}/submit', {}).status_code, 404)
        self.assertEqual(self.call(STUDENT, 'post', f'/api/activity/sessions/{session_id}/step', {}).status_code, 404)

    def test_progress_and_transactions(self):
        StudentProgress.objects.create(user_id=STUDENT['uid'], phase_number=1, status='COMPLETED', score=80)
        StudentProgress.objects.create(user_id=STUDENT['uid'], phase_number=0, status='COMPLETED')
        for index in range(3):
            CapiCoinTransaction.objects.create(
                user_id=STUDENT['uid'], amount=index, transaction_type='ACTIVITY_REWARD', reason='r',
                created_at=timezone.now() + timedelta(seconds=index),
            )
        progress = self.call(STUDENT, 'get', '/api/me/progress').json()['progress']
        self.assertEqual([row['phaseNumber'] for row in progress], [0, 1])
        transactions = self.call(STUDENT, 'get', '/api/me/transactions?offset=1x').json()['transactions']
        self.assertEqual([row['amount'] for row in transactions], [1, 0])
        self.assertEqual(len(self.call(STUDENT, 'get', '/api/me/transactions?offset=-5').json()['transactions']), 3)

    def test_trail_routes(self):
        with mock.patch.object(service, 'run', return_value=1) as run:
            self.assertEqual(self.call(STUDENT, 'post', '/api/me/trail/initialize', {}).json(), {'saved': True})
            intro = self.call(STUDENT, 'post', '/api/me/trail/introduction/complete', {}).json()
            content = self.call(STUDENT, 'post', '/api/me/trail/content/complete', {'phaseNumber': '2'}).json()
        self.assertEqual(intro, {'saved': True, 'transaction': None})
        self.assertEqual(content, {'saved': True, 'transaction': None})
        self.assertEqual(run.call_args_list[2].kwargs['phaseNumber'], 2)
        bad = self.call(STUDENT, 'post', '/api/me/trail/content/complete', {'phaseNumber': 0})
        self.assertEqual((bad.status_code, bad.json()['error']), (400, 'invalid_phase'))


class WorkshopActivityRouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(STUDENT, 'Aluna')
        now = timezone.now()
        self.context = {
            'eventId': 'e1', 'competitionPeriodId': 'p1', 'teamId': 't1', 'eventStatus': 'ACTIVE',
            'periodStatus': 'ACTIVE', 'startsAt': (now - timedelta(hours=1)).isoformat(),
            'endsAt': (now + timedelta(hours=1)).isoformat(),
        }

    def test_requires_membership_and_open_window(self):
        with mock.patch.object(workshops_service, 'my_context', return_value=None):
            response = self.call(STUDENT, 'post', '/api/workshop/activities/quiz/sessions', {})
        self.assertEqual((response.status_code, response.json()['error']), (403, 'workshop_membership_required'))
        closed = {**self.context, 'periodStatus': 'PAUSED'}
        with mock.patch.object(workshops_service, 'my_context', return_value=closed):
            response = self.call(STUDENT, 'post', '/api/workshop/activities/quiz/sessions', {})
        self.assertEqual(response.status_code, 409)
        self.assertIn('ainda não está aberta', response.json()['message'])

    def test_start_and_submit(self):
        with mock.patch.object(workshops_service, 'my_context', return_value=self.context), \
                mock.patch.object(service, 'seen_item_ids', return_value=[]):
            started = self.call(STUDENT, 'post', '/api/workshop/activities/ligar-colunas/sessions', {})
        self.assertEqual(started.status_code, 201, started.content)
        body = started.json()
        self.assertEqual((body['activityId'], body['roundSize'], len(body['items'])), ('workshop-matching-v1', 4, 4))
        session = ActivitySession.objects.get(pk=body['sessionId'])
        self.assertEqual(session.variant_id, 'ligar-colunas')
        self.assertEqual(session.answer_key['runtime']['workshopEventId'], 'e1')
        answers = [{'itemId': a['itemId'], 'answerIndex': a['correctIndex']} for a in session.answer_key['answers']]
        with mock.patch.object(workshops_service, 'my_context', return_value=self.context), \
                mock.patch.object(service, 'run', return_value=1):
            result = self.call(STUDENT, 'post', f"/api/workshop/activities/sessions/{body['sessionId']}/submit", {'answers': answers})
        self.assertEqual(result.status_code, 200, result.content)
        self.assertEqual((result.json()['score'], result.json()['rewardAmount']), (100, 100))

    def test_submit_validation(self):
        response = self.call(STUDENT, 'post', '/api/workshop/activities/sessions/abc/submit', {})
        self.assertEqual((response.status_code, response.json()['error']), (400, 'invalid_session_id'))
        with mock.patch.object(workshops_service, 'my_context', return_value=self.context):
            missing = self.call(STUDENT, 'post', '/api/workshop/activities/sessions/00000000-0000-4000-8000-000000000000/submit', {})
        self.assertEqual(missing.status_code, 404)

    def test_unknown_activity_is_internal_error_like_node(self):
        # "Atividade da oficina inválida." não começa com "A " → 500, como na API Node.
        with mock.patch.object(workshops_service, 'my_context', return_value=self.context):
            response = self.call(STUDENT, 'post', '/api/workshop/activities/nada/sessions', {})
        self.assertEqual(response.status_code, 500)


class TestModeSessionTests(ApiTestCase):
    def test_teacher_test_run_session_can_be_submitted(self):
        teacher = {'uid': 'prof-tm', 'email': 'prof-tm@teste.local'}
        self.complete_profile(teacher, 'Prof')
        User.objects.filter(uid=teacher['uid']).update(role='TEACHER')
        from core.models import TestRun
        now = timezone.now()
        run = TestRun.objects.create(created_by_uid=teacher['uid'], duration_minutes=30,
                                     starts_at=now - timedelta(minutes=1), ends_at=now + timedelta(minutes=29))
        session = ActivitySession.objects.create(
            user_id=teacher['uid'], activity_id='perigo-doce-quiz', phase_number=1, content_version='1.0',
            public_payload={}, answer_key={'items': []}, is_test=True, test_run_id=run.id,
            expires_at=now + timedelta(minutes=29),
        )
        with mock.patch.object(service, 'run', return_value=1) as fake:
            response = self.call(teacher, 'post', f'/api/activity/sessions/{session.id}/submit', {'answers': []})
        # Passa pela checagem de acesso (mesmo formato de UUID nos dois lados) e
        # chega ao motor, que recusa respostas vazias.
        self.assertEqual(response.status_code, 500)
        fake.assert_not_called()
