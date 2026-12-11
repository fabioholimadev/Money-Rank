"""Equivalência da validação e do envio de arquivos do Estúdio com a versão JS.

fixtures/studio_files_golden.json é gerado por scripts/generate_studio_files_golden.mjs.
"""
import hashlib
import json
from pathlib import Path

from django.test import SimpleTestCase

from core.engine import studio_files
from core.engine.js import EngineError

GOLDEN = json.loads((Path(__file__).parent / 'fixtures' / 'studio_files_golden.json').read_text(encoding='utf-8'))


class FakeBlob:
    def __init__(self, bucket, path):
        self.bucket, self.path = bucket, path
        self.cache_control = None
        self.metadata = None

    def upload_from_string(self, content, content_type):
        self.bucket.saved = {
            'storagePath': self.path,
            'size': len(content),
            'options': {
                'resumable': False,
                'metadata': {'contentType': content_type, 'cacheControl': self.cache_control, 'metadata': self.metadata},
            },
        }


class FakeBucket:
    name = 'money-rank.firebasestorage.app'

    def __init__(self):
        self.saved = None

    def blob(self, path):
        return FakeBlob(self, path)


def capture(fn):
    try:
        return {'ok': fn()}
    except EngineError as error:
        return {'error': error.message}


class StudioFilesGoldenTests(SimpleTestCase):
    maxDiff = None

    def test_cases(self):
        for case in GOLDEN['cases']:
            with self.subTest(case=case['label']):
                if case['normalized'] is not None:
                    def normalize():
                        result = studio_files.normalize_teacher_studio_file(case['input'])
                        content = result.pop('content')
                        return {**result, 'contentSha': hashlib.sha256(content).hexdigest()}
                    normalized = capture(normalize)
                    self.assertEqual(normalized, case['normalized'])
                if case['label'] == 'badUpload':
                    self.assertEqual(capture(lambda: studio_files.build_storage_path(
                        {'entityType': 'X', 'entityId': 'y', 'sha256': 'z', 'safeFileName': 'a'}, 'nope')), case['path'])
                    continue
                if case['path'] is not None:
                    self.assertEqual(
                        capture(lambda: studio_files.build_storage_path(normalized['ok'], GOLDEN['upload'].upper())),
                        case['path'],
                    )
                if case['upload'] is not None:
                    bucket = FakeBucket()
                    uploaded = capture(lambda: studio_files.upload_teacher_studio_file(
                        case['input'], bucket=bucket, upload_id=GOLDEN['upload'], download_token=GOLDEN['token'],
                    ))
                    self.assertEqual(uploaded, case['upload'])
                    self.assertEqual(bucket.saved, case['saved'])
