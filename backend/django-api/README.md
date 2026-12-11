# API Django do Money Rank

API em Python/Django que substitui aos poucos a API Node (`backend/render-api`). Ela usa o mesmo PostgreSQL, o mesmo login Firebase e o mesmo formato de JSON.

O plano completo e a situação das rotas estão em [`docs/MIGRACAO_DJANGO_POWER_BI.md`](../../docs/MIGRACAO_DJANGO_POWER_BI.md).

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py test --settings=moneyrank.test_settings
```

Para rodar contra o emulador local:

```powershell
$env:DATABASE_URL = "postgresql://postgres@127.0.0.1:5432/money-rank-db"
$env:APP_CHECK_ENFORCEMENT = "false"
.venv\Scripts\python manage.py runserver 8000
```

Em produção: `MONEYRANK_ENV=production`, `DJANGO_SECRET_KEY`, `DATABASE_URL`, `FIREBASE_PROJECT_ID`, `FIREBASE_CLIENT_EMAIL`, `FIREBASE_PRIVATE_KEY`, `FIREBASE_STORAGE_BUCKET`, `FRONTEND_ORIGIN`, `TEACHER_EMAILS`, `ADMIN_EMAILS` e `DJANGO_ALLOWED_HOSTS`. Comando: `gunicorn moneyrank.wsgi`.
