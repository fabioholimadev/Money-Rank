"""Verificação contra um PostgreSQL com o esquema real do SQL Connect.

Roda as consultas e escritas da API Django dentro de uma transação que é
desfeita no fim: nenhum dado fica gravado. Use só com o banco local
(emulador SQL Connect ou Postgres do Docker), nunca com produção.

    $env:DATABASE_URL = "postgresql://postgres@127.0.0.1:5432/money-rank-db"
    .venv\\Scripts\\python scripts\\smoke_postgres.py
"""
import os
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'moneyrank.settings')
os.environ['MONEYRANK_MANAGED_TABLES'] = 'false'

url = os.environ.get('DATABASE_URL', '')
if not any(host in url for host in ('127.0.0.1', 'localhost', '@dataconnect', '@postgres')):
    raise SystemExit('Defina DATABASE_URL apontando para um banco local.')

import django  # noqa: E402

django.setup()

from django.db import transaction  # noqa: E402

from core.auth import FirebaseIdentity  # noqa: E402
from core.models import School, User  # noqa: E402
from core.services import admin as admin_service  # noqa: E402
from core.services import profile as profile_service  # noqa: E402
from core.validation import normalize_profile_input  # noqa: E402


class Rollback(Exception):
    pass


run = uuid.uuid4().hex[:6]
admin = FirebaseIdentity(uid=f'smoke-admin-{run}', email=f'smoke-admin-{run}@teste.local', email_verified=True)
teacher = FirebaseIdentity(uid=f'smoke-prof-{run}', email=f'smoke-prof-{run}@teste.local', email_verified=True)

overview = admin_service.load_admin_overview()
print('leitura ok:', {key: len(overview[key]) for key in ('schools', 'users', 'invites', 'workshops')})

try:
    with transaction.atomic():
        for identity, name in ((admin, 'Smoke Admin'), (teacher, 'Smoke Prof')):
            user = profile_service.upsert_my_profile(identity, normalize_profile_input({
                'preferredName': name, 'classGroup': 'THIRD_DSA', 'avatarId': 'CAPI_CIENTISTA',
            }))
            assert user.profile_completed and user.role == 'STUDENT', user.role
        school = admin_service.create_school({'name': f'Escola Smoke {run}', 'city': None, 'state': 'CE'}, admin.uid)
        assert school and School.objects.filter(id=school['id']).exists()
        result = admin_service.assign_teacher(teacher.email, school['id'], admin.uid)
        assert result['status'] == 'PROMOTED', result
        assert User.objects.get(uid=teacher.uid).role == 'TEACHER'
        tree = admin_service.load_admin_overview()['tree']
        node = next(item for item in tree['schools'] if item['id'] == school['id'])
        assert [item['uid'] for item in node['teachers']] == [teacher.uid]
        assert admin_service.set_user_school(admin.uid, school['id'])['schoolId'] == school['id']
        assert admin_service.revoke_teacher(teacher.uid)
        print('escrita ok: perfil, escola, promoção, árvore, vínculo e revogação')
        raise Rollback
except Rollback:
    print('transação desfeita: nenhum dado foi gravado')
