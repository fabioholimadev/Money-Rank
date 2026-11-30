"""Porte de functions/src/teacherStudioStorage.js (arquivos do Estúdio editorial).

A validação (nome, extensão, MIME, Base64 e assinatura do arquivo) tem as
mesmas mensagens da versão JS e é conferida por test_studio_files_golden.py.
O envio usa o Firebase Storage pelo firebase-admin, com os mesmos metadados.
"""
import base64
import binascii
import hashlib
import math
import os
import re
import unicodedata
import uuid
from urllib.parse import quote

from .editorial import js_length, js_trim
from .js import EngineError, coalesce, js_string

MAX_FILE_BYTES = 8 * 1024 * 1024
UUID_PATTERN = re.compile(r'^[0-9a-f]{8}-[0-9a-f]{4}-[1-8][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$', re.IGNORECASE)
UID_PATTERN = re.compile(r'^[A-Za-z0-9:_-]{1,128}$')
BASE64_PATTERN = re.compile(r'^(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?$')
DATA_URL = re.compile(r'^data:([^;,]+);base64,([A-Za-z0-9+/=]+)$', re.IGNORECASE)
ENTITY_TYPES = {'LEARNING_MODULE', 'ACTIVITY_DEFINITION'}
FILE_TYPES = {
    'pdf': {'assetType': 'DOCUMENT', 'mimeType': 'application/pdf', 'signature': 'pdf'},
    'ppt': {'assetType': 'SLIDES', 'mimeType': 'application/vnd.ms-powerpoint', 'signature': 'ole'},
    'pptx': {
        'assetType': 'SLIDES',
        'mimeType': 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
        'signature': 'pptx',
    },
    'doc': {'assetType': 'DOCUMENT', 'mimeType': 'application/msword', 'signature': 'ole'},
    'docx': {
        'assetType': 'DOCUMENT',
        'mimeType': 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
        'signature': 'docx',
    },
}
# FILE_TYPES['constructor'] no JS devolve a função Object (verdadeira, sem
# mimeType): o arquivo passa da extensão e é recusado no MIME.
PROTOTYPE_EXTENSIONS = {'constructor'}
OLE = bytes([0xD0, 0xCF, 0x11, 0xE0, 0xA1, 0xB1, 0x1A, 0xE1])
ZIP_PREFIXES = (bytes([0x50, 0x4B, 0x03, 0x04]), bytes([0x50, 0x4B, 0x05, 0x06]), bytes([0x50, 0x4B, 0x07, 0x08]))


def _text(value):
    return js_trim(js_string(coalesce(value, '')))


def _require_object(value):
    if not isinstance(value, dict):
        raise EngineError('Arquivo do material inválido.')
    return value


def _actor_uid(value):
    actor_uid = _text(value)
    if not UID_PATTERN.match(actor_uid):
        raise EngineError('Professor responsável pelo arquivo inválido.')
    return actor_uid


def _entity_type(value):
    entity_type = _text(value).upper()
    if entity_type not in ENTITY_TYPES:
        raise EngineError('Tipo editorial do arquivo inválido.')
    return entity_type


def _entity_id(value):
    entity_id = _text(value).lower()
    if not UUID_PATTERN.match(entity_id):
        raise EngineError('Versão editorial do arquivo inválida.')
    return entity_id


def _file_name(value):
    display_name = _text(value)
    has_control = any(ord(char) <= 31 or ord(char) == 127 for char in display_name)
    if (js_length(display_name) < 3 or js_length(display_name) > 160 or has_control
            or '/' in display_name or '\\' in display_name):
        raise EngineError('Nome do arquivo inválido.')
    match = re.search(r'\.([A-Za-z0-9]+)$', display_name)
    extension = match.group(1).lower() if match else None
    if extension in PROTOTYPE_EXTENSIONS:
        file_type = {}
    else:
        file_type = FILE_TYPES.get(extension)
    if file_type is None:
        raise EngineError('Formato não permitido. Use PDF, PPT, PPTX, DOC ou DOCX.')
    stem = unicodedata.normalize('NFKD', display_name[:-(len(extension) + 1)])
    stem = re.sub('[̀-ͯ]', '', stem).lower()
    stem = re.sub('[^a-z0-9]+', '-', stem).strip('-')[:80].rstrip('-') or 'material'
    return {
        'displayName': display_name,
        'extension': extension,
        'fileType': file_type,
        'safeFileName': f'{stem}.{extension}',
    }


def _split_data_url(value):
    text = _text(value)
    if not text.lower().startswith('data:'):
        return None, text
    match = DATA_URL.match(text)
    if not match:
        raise EngineError('Conteúdo Base64 inválido.')
    return match.group(1).lower(), match.group(2)


def _decode_base64(value):
    declared, encoded = _split_data_url(value)
    maximum_encoded = 4 * math.ceil(MAX_FILE_BYTES / 3)
    if (not encoded or len(encoded) > maximum_encoded or len(encoded) % 4 != 0
            or not BASE64_PATTERN.match(encoded)):
        raise EngineError('Conteúdo Base64 inválido ou acima do limite permitido.')
    try:
        content = base64.b64decode(encoded, validate=True)
    except (binascii.Error, ValueError) as error:
        raise EngineError('Conteúdo Base64 inválido ou acima do limite permitido.') from error
    if not content or len(content) > MAX_FILE_BYTES or base64.b64encode(content).decode('ascii') != encoded:
        raise EngineError('Conteúdo Base64 inválido ou acima do limite permitido.')
    return content, declared


def _valid_signature(content, signature):
    if signature == 'pdf':
        return content[:5] == b'%PDF-'
    if signature == 'ole':
        return content.startswith(OLE)
    if signature in ('docx', 'pptx'):
        directory = b'word/' if signature == 'docx' else b'ppt/'
        return content.startswith(ZIP_PREFIXES) and directory in content
    return False


def _mime_type(value, file_type, declared):
    mime_type = _text(value).lower()
    if mime_type != file_type.get('mimeType'):
        raise EngineError('O tipo MIME não corresponde à extensão do arquivo.')
    if declared and declared != mime_type:
        raise EngineError('O tipo MIME do Base64 não corresponde ao arquivo.')
    return mime_type


def normalize_teacher_studio_file(value):
    data = _require_object(value)
    actor_uid = _actor_uid(data.get('actorUid'))
    entity_type = _entity_type(data.get('entityType'))
    entity_id = _entity_id(data.get('entityId'))
    file_name = _file_name(data.get('fileName'))
    content, declared = _decode_base64(data.get('base64'))
    mime_type = _mime_type(data.get('mimeType'), file_name['fileType'], declared)
    if not _valid_signature(content, file_name['fileType'].get('signature')):
        raise EngineError('O conteúdo não corresponde ao formato informado.')
    return {
        'actorUid': actor_uid,
        'entityType': entity_type,
        'entityId': entity_id,
        'assetType': file_name['fileType']['assetType'],
        'displayName': file_name['displayName'],
        'safeFileName': file_name['safeFileName'],
        'mimeType': mime_type,
        'sizeBytes': len(content),
        'sha256': hashlib.sha256(content).hexdigest(),
        'content': content,
    }


def build_storage_path(file, upload_id=None):
    safe_upload_id = str(upload_id or uuid.uuid4()).strip().lower()
    if not UUID_PATTERN.match(safe_upload_id):
        raise EngineError('Identificador do upload inválido.')
    entity_directory = file['entityType'].lower().replace('_', '-')
    return '/'.join([
        'teacher-studio',
        entity_directory,
        file['entityId'],
        f"{file['sha256'][:16]}-{safe_upload_id}-{file['safeFileName']}",
    ])


def _encode_uri_component(text):
    return quote(text, safe="-_.!~*'()")


def download_url(bucket_name, storage_path, token):
    emulator = os.environ.get('STORAGE_EMULATOR_HOST')
    origin = f'http://{emulator}' if emulator else 'https://firebasestorage.googleapis.com'
    return f'{origin}/v0/b/{_encode_uri_component(bucket_name)}/o/{_encode_uri_component(storage_path)}?alt=media&token={token}'


def upload_teacher_studio_file(value, *, bucket=None, upload_id=None, download_token=None):
    from ..firebase import storage_bucket

    normalized = normalize_teacher_studio_file(value)
    token = str(download_token or uuid.uuid4())
    if not UUID_PATTERN.match(token):
        raise EngineError('Token de download inválido.')
    storage_path = build_storage_path(normalized, upload_id)
    bucket = bucket or storage_bucket()
    blob = bucket.blob(storage_path)
    blob.cache_control = 'private, max-age=0, no-transform'
    blob.metadata = {
        'firebaseStorageDownloadTokens': token,
        'sha256': normalized['sha256'],
        'actorUid': normalized['actorUid'],
        'entityType': normalized['entityType'],
        'entityId': normalized['entityId'],
    }
    blob.upload_from_string(normalized['content'], content_type=normalized['mimeType'])
    return {
        'entityType': normalized['entityType'],
        'entityId': normalized['entityId'],
        'assetType': normalized['assetType'],
        'displayName': normalized['displayName'],
        'url': download_url(bucket.name, storage_path, token),
        'storagePath': storage_path,
        'mimeType': normalized['mimeType'],
        'sizeBytes': normalized['sizeBytes'],
        'sha256': normalized['sha256'],
    }


def delete_teacher_studio_file(storage_path, *, bucket=None):
    from ..firebase import storage_bucket

    path = js_trim(js_string(coalesce(storage_path, '')))
    if not path.startswith('teacher-studio/'):
        raise EngineError('Caminho de arquivo editorial inválido.')
    bucket = bucket or storage_bucket()
    blob = bucket.blob(path)
    try:
        blob.delete()
    except Exception as error:  # ignoreNotFound, como na versão JS
        if getattr(error, 'code', None) != 404:
            raise
