# Migração para Python/Django e Power BI

**Branch:** `feat/django-api` (a partir de `feat/admin-escolas-redesign`)
**Início:** 28/11/2026

## 1. Estratégia

A API Node (`backend/render-api`, cerca de 1.700 linhas mais 5.700 linhas de SQL em `dataconnect/connector`) não é reescrita de uma vez. A troca é feita **rota por rota**, com as duas APIs convivendo:

1. A API Django (`backend/django-api`) usa **o mesmo PostgreSQL**. Os modelos espelham as 23 tabelas do `dataconnect/schema/schema.gql` com `managed = False`, então o Django não altera o esquema enquanto o SQL Connect for o dono dele.
2. Cada rota portada mantém **o mesmo caminho e o mesmo JSON**. O frontend não muda: basta apontar aquele caminho para o Django.
3. A autenticação continua no Firebase Auth (Google), com o mesmo ID token e o mesmo App Check. Não há troca de login para os usuários.
4. Quando todas as rotas estiverem no Django, o esquema passa a ser do Django (migrações), e o SQL Connect e a API Node são desligados.

Por que não reescrever tudo de uma vez: as regras de pontos, períodos, sequência, oficinas e modo de teste estão espalhadas entre `server.mjs`, `functions/src` (cerca de 2.900 linhas) e o SQL das operações. Uma reescrita única pararia o site por semanas e arriscaria mudar regras sem querer. Rota por rota, cada passo é testável e reversível.

## 2. O que já está no Django (fase 1)

| Rota | Situação |
| --- | --- |
| `GET /healthz`, `GET /readyz` | portadas |
| `GET /api/me/profile`, `PUT /api/me/profile` | portadas, incluindo promoção por `TEACHER_EMAILS`, `ADMIN_EMAILS` e aceite de convite |
| `GET /api/admin/overview` | portada (ORM, sem SQL bruto) |
| `POST /api/admin/schools`, `PUT /api/admin/schools/:id` | portadas |
| `POST /api/admin/teachers`, `DELETE /api/admin/teachers/:uid` | portadas |
| `DELETE /api/admin/invites/:id`, `PUT /api/admin/users/:uid/school` | portadas |

**Fase 2 (29/11/2026):**

| Rota | Situação |
| --- | --- |
| `GET /api/period` | portada: estado do período, sessão de teste do professor (com expiração das vencidas) e turma |
| `GET /api/ranking` | portada (SQL bruto igual ao `GetGlobalRankings`) |
| `GET /api/teacher/periods` | portada, com `allowedActions` e `recognizedByApi` |
| `GET /api/teacher/dashboard` | portada (SQL bruto igual ao `GetTeacherDashboard`) |
| `GET /api/export.xlsx` | portada com openpyxl: mesmas 6 abas, mesmas colunas, aluno pseudonimizado e sem respostas |

Como foi feito:

- `core/services/periods.py`: `periodStateFromPeriods`, `allowedPeriodActions`, períodos visíveis, períodos do professor, sessão de teste e vínculo de turma, pelo ORM.
- `core/activity_access.py`: porte de `functions/src/activityAccess.js`, que a fase 4 também vai usar.
- `core/services/report_sql.py`: SQL do ranking, do painel e da exportação, **copiado sem alteração** de `queries.gql` (gerado por script). Ele usa `DENSE_RANK`, `FILTER`, `GENERATE_SERIES` e o `ROUND` do PostgreSQL. Reescrever no ORM mudaria empates e arredondamentos, então essas consultas só rodam no PostgreSQL. `row_to_json` mantém o formato de datas da API Node.
- `core/services/export.py`: a planilha.

Diferença intencional: a API Node devolve o UUID sem hífens nos campos que vêm da consulta tipada (`/api/period`: `periods[].id`, `selectedPeriodId`, `periodId`; e o `periodId` do Resumo da planilha). O Django usa sempre o formato canônico com hífens, igual às rotas do professor. O frontend só exibe esses valores do aluno; a lista do professor, que compara IDs, já vinha com hífens.

Comportamento mantido de propósito: `/api/period` para uma conta sem perfil no banco responde 500 (`student_profile_required`), como na API Node.

**Fase 3 (29/11/2026):**

| Rota | Situação |
| --- | --- |
| `GET /api/workshop/context`, `GET /api/workshop/team?code=` | portadas |
| `POST /api/workshop/join` | portada: completa o perfil, entra na equipe e herda a escola da oficina |
| `GET /api/workshop/ranking` | portada |
| `GET /api/teacher/workshops`, `POST /api/teacher/workshops` | portadas |
| `POST /api/teacher/workshops/standalone` | portada (período WORKSHOP e oficina) |
| `GET`/`POST /api/teacher/workshops/:id/teams`, `DELETE .../teams/:teamId` | portadas, com link do QR (`joinUrl`) |
| `GET /api/teacher/workshops/:id/ranking`, `GET .../dashboard` | portadas; o painel troca o UID do aluno por uma chave pseudônima |

As atividades da oficina (`/api/workshop/activities/*`) ficam para a fase 4, junto com o motor de atividades.

Como foi feito:

- `core/services/workshop_sql.py`: SQL das 12 operações de oficina (6 consultas e 6 alterações), **copiado sem alteração** de `queries.gql` e `mutations.gql`, gerado por script.
- `core/services/workshops.py`: o serviço. `core/views_workshops.py`: as rotas. `core/validation.py`: porte de `workshop.mjs`.
- `core/services/sql.py` ganhou `execute` (equivale a `_execute`) e `execute_returning_first` (equivale a `_executeReturningFirst`).
- As escritas não usam transação única, igual à API Node: entrar na equipe e herdar a escola são dois comandos.

Estrutura:

- `moneyrank/settings.py`: configuração por variáveis de ambiente (`DATABASE_URL`, `FIREBASE_*`, `TEACHER_EMAILS`, `ADMIN_EMAILS`, `FRONTEND_ORIGIN`, `DJANGO_SECRET_KEY`, `MONEYRANK_ENV`).
- `core/models.py`: as 23 tabelas.
- `core/auth.py`: ID token do Firebase e App Check. Os cabeçalhos `x-test-*` só valem com `MONEYRANK_ENV=test`.
- `core/access.py`: papéis de professor e admin com cache de 30 s e falha fechada.
- `core/validation.py`: porte de `admin.mjs` e das regras do perfil.
- `core/services/`: regras de perfil, administração, períodos, relatórios e oficinas.
- `core/errors.py`: mesmo formato de erro da API Node (`error`, `message`, `requestId`).

## 3. Testes

```powershell
cd backend/django-api
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py test --settings=moneyrank.test_settings
```

- 18 testes (validações, árvore do admin e fluxo completo pela API em SQLite).
- `scripts/smoke_postgres.py`: roda perfil, escola, promoção, árvore, vínculo e revogação no **PostgreSQL real do emulador**, dentro de uma transação desfeita no fim. Validado em 28/11/2026 com o esquema atual.
- `GET /readyz` do Django e da API Node devolveram os mesmos 140 itens ativos no mesmo banco.
- 47 testes no total depois da fase 2 (regras de período, ações permitidas, acesso a atividades, formatos de data, planilha e rotas).
- `scripts/compare_phase2.py`: chama a API Node e a API Django, as duas em modo de teste no mesmo banco, e compara o JSON e as células das planilhas. São 20 casos: aluno, professor, filtros de turma, limites, IDs inválidos, acesso negado e exportação sem período. Com `--open-window`, abre por alguns segundos um período DRAFT e repete tudo. Em 29/11/2026 os 40 casos deram iguais. Para rodar, suba a API Node com `NODE_ENV=test` e o Django com `MONEYRANK_ENV=test` e `DATABASE_URL` do emulador (instruções no topo do script).
- 64 testes no total depois da fase 3 (validações de oficina e rotas com o SQL substituído por dados fixos).
- `scripts/compare_phase3.py <uid-professor>`: roda o mesmo fluxo de oficina nas duas APIs. São 30 passos: criação, equipes, exclusão, código, inscrição, rankings, painel, renomeação e erros. IDs e códigos gerados viram marcadores. Depois faz a leitura cruzada: a oficina de cada API é lida pelas duas, 10 casos que precisam dar idênticos. No fim, encerra os períodos criados. Em 29/11/2026 os 40 casos deram iguais.

Rodar localmente contra o emulador (o PGlite escuta em `127.0.0.1:5432`):

```powershell
$env:DATABASE_URL = "postgresql://postgres@127.0.0.1:5432/money-rank-db"
$env:APP_CHECK_ENFORCEMENT = "false"
.venv\Scripts\python manage.py runserver 8000
```

No Docker, o serviço `api-django` sobe em http://localhost:8000. O proxy do contêiner do banco expõe o PostgreSQL do emulador na porta 5433 da rede interna.

## 4. Próximas fases

| Fase | Rotas | Observações |
| --- | --- | --- |
| 2 | `/api/teacher/periods`, `/api/period`, `/api/ranking`, `/api/teacher/dashboard`, `/api/export.xlsx` | **concluída em 29/11/2026** |
| 3 | `/api/teacher/workshops*`, `/api/workshop/*` | **concluída em 29/11/2026** (menos `/api/workshop/activities/*`, que foi para a fase 4) |
| 4 | `/api/activity/sessions/*`, `/api/workshop/activities/*`, `/api/me/trail/*`, `/api/me/progress`, `/api/me/transactions` | motor de atividades e economia (`functions/src/activityEngine.js`, `workshopActivityEngine.js`); exige testes de equivalência com a versão Node |
| 5 | `/api/actions/:action`, `/api/teacher/test-mode/*`, `/api/teacher/diagnostics`, Estúdio | ações de professor, modo de teste e conteúdo editorial |
| 6 | troca de dono do esquema | `inspectdb` para comparar, primeira migração com `--fake-initial`, desligar SQL Connect e API Node |

Antes da fase 6, o `frontend/src/services/studentDataService.js` precisa parar de usar o SDK do SQL Connect direto do navegador (`frontend/src/lib/dataConnectClient.js`) e passar a chamar a API.

**Como o frontend passa a usar o Django:** hoje existe uma única `VITE_API_URL`. A forma recomendada é colocar um proxy na frente (por exemplo, um serviço web no Render ou um Caddy/Nginx) que manda os caminhos já portados para o Django e o resto para o Node. Assim o frontend não muda e cada rota vira um item de configuração.

## 5. Power BI

O Power BI não depende da migração. Ele pode ler o PostgreSQL atual.

`backend/django-api/powerbi/analytics_views.sql` cria o schema `analytics` com 9 views:

- **Dimensões:** `dim_schools`, `dim_students`, `dim_teachers`, `dim_competition_periods`, `dim_workshops`.
- **Fatos:** `fact_activity_attempts`, `fact_student_progress`, `fact_coin_transactions`, `fact_workshop_participation`.

As views excluem dados de teste e não expõem e-mails de alunos. Elas também trazem data e hora locais (Fortaleza) para os gráficos por dia e por horário. `scripts/check_powerbi_views.py` cria as views num banco local, consulta cada uma e desfaz tudo; em 28/11/2026 as 9 views funcionaram no esquema real.

Ligação:

1. No banco, rode o script e crie o usuário `powerbi_reader` só com leitura do schema `analytics` (comandos no topo do arquivo).
2. No Power BI Desktop: **Obter dados → Banco de dados PostgreSQL**, servidor do Cloud SQL, banco `money-rank-db`, usuário `powerbi_reader`.
3. Relacione `student_uid`, `school_id`, `workshop_id` e `period_id` entre fatos e dimensões.
4. Para atualizar no Power BI Service, use um **gateway de dados local** ou libere o IP do gateway no Cloud SQL.

Sugestões de painéis para o professor:

- taxa de acerto por fase e atividade (`fact_activity_attempts`);
- tempo até concluir cada fase (`fact_student_progress.seconds_to_complete`);
- engajamento por dia e hora;
- comparação entre turmas e escolas;
- participação por oficina e equipe.

## 6. Decisões pendentes (`DECISION_REQUIRED`)

- **Hospedagem da API Django:** serviço Python no Render (`gunicorn moneyrank.wsgi`) ao lado da API Node durante a transição?
- **Proxy de rotas:** qual serviço faz a divisão Node/Django em produção.
- **Acesso do Power BI ao Cloud SQL:** IP público com redes autorizadas ou gateway com o Cloud SQL Auth Proxy. Tem custo e impacto de segurança, então a escolha é sua.
- **Manter ou sair do SQL Connect no fim:** sair simplifica (só Django e PostgreSQL), mas exige reescrever as consultas do navegador (`studentDataService.js`).
- **Defeito anterior de `DeleteTeacherCompetitionPeriod`:** será corrigido naturalmente quando a fase 2/5 portar os períodos para o ORM.
