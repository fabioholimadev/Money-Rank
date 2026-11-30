"""Fase 5, parte 2: rotas do Estúdio editorial.

Leituras, seed e criação de rascunho rodam pelo ORM no SQLite; o SQL de
atualização, revisão e publicação é substituído por dublês. A validação tem
os testes golden próprios e a equivalência com a API Node é conferida por
scripts/compare_phase5_studio.py.
"""
from unittest import mock

from core.models import ActivityDefinitionVersion, EditorialAuditLog, LearningModuleVersion, ResearchReview, User
from core.services import studio

from .test_api import STUDENT, TEACHER, ApiTestCase


class StudioRouteTests(ApiTestCase):
    def setUp(self):
        super().setUp()
        self.complete_profile(TEACHER, 'Prof Teste')
        User.objects.filter(uid=TEACHER['uid']).update(role='TEACHER')
        self.complete_profile(STUDENT, 'Aluna')

    def act(self, who, action, body):
        return self.call(who, 'post', f'/api/actions/{action}', body)

    def test_published_content_seeds_once(self):
        response = self.act(STUDENT, 'published-learning-content', {'moduleKey': 'perigo-doce'})
        self.assertEqual(response.status_code, 200, response.content)
        self.assertEqual((response.json()['moduleKey'], response.json()['version']), ('perigo-doce', 1))
        self.assertEqual(LearningModuleVersion.objects.count(), 5)
        self.assertEqual(ActivityDefinitionVersion.objects.count(), 4)
        self.act(STUDENT, 'published-activity-catalog', {'activityKey': 'custo-vicio'})
        self.assertEqual(EditorialAuditLog.objects.count(), 9)
        quiz = self.act(STUDENT, 'published-activity-catalog', {'activityKey': 'perigo-doce-quiz'}).json()
        self.assertIsNone(quiz['payload'])
        missing = self.act(STUDENT, 'published-learning-content', {'moduleKey': 'nada'})
        self.assertEqual((missing.status_code, missing.json()['error']), (404, 'published_content_not_found'))
        invalid = self.act(STUDENT, 'published-learning-content', {'moduleKey': 'A B'})
        self.assertEqual(invalid.status_code, 500)  # "Identificador ..." não começa com "O ", "A " ou "Um "

    def test_studio_requires_teacher_and_loads(self):
        self.assertEqual(self.act(STUDENT, 'teacher-studio-load', {}).status_code, 403)
        body = self.act(TEACHER, 'teacher-studio-load', {}).json()
        self.assertEqual(body['teacher'], {'authorized': True})
        self.assertEqual([item['key'] for item in body['learningModules']],
                         ['custo-vicio', 'engenharia-desejo', 'ilusao-dinheiro', 'introducao', 'perigo-doce'])
        self.assertEqual(len(body['audit']), 9)

    def test_draft_lifecycle(self):
        created = self.act(TEACHER, 'teacher-studio-create-draft', {'type': 'learning_module', 'key': 'introducao'}).json()
        self.assertEqual(created['version'], 2)
        again = self.act(TEACHER, 'teacher-studio-create-draft', {'type': 'LEARNING_MODULE', 'key': 'introducao'}).json()
        self.assertEqual(again, created)
        draft = LearningModuleVersion.objects.get(pk=created['versionId'])
        self.assertEqual((draft.status, draft.change_summary), ('DRAFT', 'Nova versão em edição'))
        payload = draft.payload
        payload['materialSlots']['video']['embedUrl'] = 'https://youtu.be/LKXPRhJjOpQ?start=30'
        with mock.patch.object(studio, '_run', return_value=1) as run:
            saved = self.act(TEACHER, 'teacher-studio-save-draft', {
                'type': 'LEARNING_MODULE', 'versionId': created['versionId'].replace('-', ''),
                'title': ' Introdução  nova ', 'changeSummary': 'Ajuste do vídeo', 'payload': payload,
            })
        self.assertEqual(saved.status_code, 200, saved.content)
        kwargs = run.call_args.kwargs
        self.assertEqual(kwargs['title'], 'Introdução nova')
        self.assertEqual(kwargs['payload']['materialSlots']['video']['embedUrl'],
                         'https://www.youtube-nocookie.com/embed/LKXPRhJjOpQ?start=30')
        with mock.patch.object(studio, '_run', return_value=0):
            refused = self.act(TEACHER, 'teacher-studio-submit-review', {'type': 'LEARNING_MODULE', 'versionId': created['versionId']})
        self.assertEqual(refused.status_code, 500)  # "Somente ..." vira 500, como na API Node
        not_found = self.act(TEACHER, 'teacher-studio-create-draft', {'type': 'LEARNING_MODULE', 'key': 'nao-existe'})
        self.assertEqual(not_found.status_code, 500)

    def test_publish_requires_review_and_approval(self):
        created = self.act(TEACHER, 'teacher-studio-create-draft', {'type': 'ACTIVITY_DEFINITION', 'key': 'perigo-doce-quiz'}).json()
        refused = self.act(TEACHER, 'teacher-studio-publish', {'type': 'ACTIVITY_DEFINITION', 'versionId': created['versionId']})
        self.assertEqual(refused.status_code, 500)
        ActivityDefinitionVersion.objects.filter(pk=created['versionId']).update(status='IN_REVIEW')
        pending = self.act(TEACHER, 'teacher-studio-publish', {'type': 'ACTIVITY_DEFINITION', 'versionId': created['versionId']})
        self.assertEqual(pending.status_code, 409)
        self.assertIn('ainda não possui aprovação pedagógica', pending.json()['message'])

    def test_research(self):
        bad = self.act(TEACHER, 'teacher-studio-create-research', {'proposedBy': 'aluno'})
        self.assertEqual(bad.status_code, 500)
        created = self.act(TEACHER, 'teacher-studio-create-research', {
            'activityKey': 'perigo-doce-quiz', 'factKey': 'fato-1', 'title': 'Fonte',
            'claim': 'Uma afirmação longa o bastante.', 'sourceUrl': 'https://EXAMPLE.com/a/../b',
        }).json()
        review = ResearchReview.objects.get(pk=created['reviewId'])
        self.assertEqual((review.source_url, review.status), ('https://example.com/b', 'PENDING_TEACHER_REVIEW'))
        with mock.patch.object(studio, '_run', return_value=1) as run:
            reviewed = self.act(TEACHER, 'teacher-studio-review-research', {
                'reviewId': created['reviewId'], 'status': 'teacher_approved', 'reviewNotes': '  Conferida  ',
            }).json()
        self.assertEqual(reviewed, {'id': created['reviewId'], 'status': 'TEACHER_APPROVED'})
        self.assertEqual(run.call_args.kwargs['reviewNotes'], 'Conferida')
        with mock.patch.object(studio, '_run', return_value=0):
            again = self.act(TEACHER, 'teacher-studio-review-research', {'reviewId': created['reviewId'], 'status': 'REJECTED'})
        self.assertEqual(again.status_code, 409)

    def test_upload_cleans_file_when_metadata_is_refused(self):
        uploaded = {'storagePath': 'teacher-studio/x/y/z.pdf'}
        with mock.patch.object(studio.studio_files, 'upload_teacher_studio_file', return_value=uploaded), \
                mock.patch.object(studio, 'create_asset_metadata', side_effect=studio.EngineError('O arquivo só pode ser associado a um rascunho por um professor autorizado.')), \
                mock.patch.object(studio.studio_files, 'delete_teacher_studio_file') as delete:
            response = self.act(TEACHER, 'teacher-studio-upload-asset', {
                'type': 'LEARNING_MODULE', 'versionId': '3f2a9c1e-5b7d-4e8f-9a0b-1c2d3e4f5a6b',
            })
        self.assertEqual(response.status_code, 409)
        delete.assert_called_once_with('teacher-studio/x/y/z.pdf')
