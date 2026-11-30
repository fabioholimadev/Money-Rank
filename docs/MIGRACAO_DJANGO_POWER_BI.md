# Migração para Python/Django e Power BI

**Branch:** `feat/django-api` (a partir de `feat/admin-escolas-redesign`)
**Início:** 28/11/2026

## 1. Estratégia

A API Node (`backend/render-api`, cerca de 1.700 linhas mais 5.700 linhas de SQL em `dataconnect/connector`) não é reescrita de uma vez. A troca é feita **rota por rota**, com as duas APIs convivendo:

1. A API Django (`backend/django-api`) usa **o mesmo PostgreSQL**. Os modelos espelham as 22 tabelas do `dataconnect/schema/schema.gql`. Enquanto o SQL Connect for o dono do esquema, o Django não roda migrações no banco de produção (veja a fase 6).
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

**Fase 4 (29/11/2026):**

| Rota | Situação |
| --- | --- |
| `POST /api/activity/sessions/start` | portada: sorteio das questões (fases 1 a 4), sessão normal ou de modo de teste |
| `POST /api/activity/sessions/:id/step` | portada: missão da fase 3 etapa por etapa |
| `POST /api/activity/sessions/:id/submit` | portada: correção, recompensa, sequência, progresso e repetição idempotente |
| `POST /api/workshop/activities/:key/sessions`, `POST /api/workshop/activities/sessions/:id/submit` | portadas |
| `POST /api/me/trail/initialize`, `.../introduction/complete`, `.../content/complete` | portadas |
| `GET /api/me/progress`, `GET /api/me/transactions` | portadas |

Como foi feito:

- `core/engine/activity.py` e `core/engine/workshop.py`: porte de `functions/src/activityEngine.js` e `workshopActivityEngine.js`, com as mesmas mensagens e a mesma ordem de sorteios.
- `core/engine/js.py`: a semântica do JavaScript que o motor usa. Inclui `Math.round` (empate para cima, ao contrário do `round` do Python), `Number()`, `String()`, `Number.isInteger`, verdadeiro e falso (lista vazia é verdadeira) e `undefined` (a chave some do JSON).
- `core/engine/data/`: banco de questões da oficina e versão do banco pedagógico, gerados de `functions/src` por `scripts/export_engine_data.mjs`.
- `core/services/activity_sql.py`: SQL de 11 operações (pontuação, sequência, recompensa, trilha, modo de teste), **copiado sem alteração** e gerado por script, com o nome de cada parâmetro (`PARAMS`), porque a ordem dos `$N` não segue a declaração.
- `core/services/activities.py` e `core/views_activities.py`: leituras e criação de sessão pelo ORM; o resto pelo SQL copiado.
- Erros do motor seguem a regra da API Node: mensagem que começa com "O ", "A " ou "Um " vira 409 `operation_refused`; as outras viram 500.

**Defeito encontrado na API Node (corrigido nas duas em 29/11/2026):** um professor em modo de teste não conseguia enviar a atividade que acabou de iniciar. A API Node comparava o `testRunId` da sessão, que vem da consulta tipada sem hífens, com o da execução de teste, que vem do SQL com hífens. Os dois nunca eram iguais, a resposta era 409 `test_run_expired_or_mismatched` e a tentativa não era gravada. O mesmo acontecia no envio da atividade de oficina em modo de teste (`teacher_test_mode_required`). A API Node agora normaliza os dois lados com `canonicalUuid` em `server.mjs` (etapa, envio e envio da oficina em modo de teste), com teste em `backend/render-api/test/server.test.mjs`. O Django já usava o mesmo formato nos dois lados.

**Fase 5, parte 1 (30/11/2026): ações de período, modo de teste e diagnóstico.**

| Rota | Situação |
| --- | --- |
| `POST /api/actions/teacher-period-create`, `-update`, `-status`, `-delete` | portadas (a compensação de pontos no encerramento roda na mesma transação) |
| `GET /api/teacher/test-mode`, `POST .../start`, `POST .../end`, `DELETE .../data` | portadas |
| `POST /api/teacher/test-mode/workshop/activities/:key/sessions`, `.../sessions/:id/submit` | portadas |
| `GET /api/teacher/diagnostics` | portada |
| `POST /api/actions/teacher-studio-*`, `published-learning-content`, `published-activity-catalog` | portadas na parte 2 (abaixo) |

Como foi feito:

- `core/period_validation.py`: porte de `functions/src/competitionPeriod.js` e de `normalizeTestDuration`, com as mesmas mensagens; elas viram 409 `operation_refused` pela mesma regra da API Node.
- `core/services/teacher_sql.py`: SQL de 9 operações, **copiado sem alteração** e gerado por script.
- `core/services/teacher_tools.py` e `core/views_teacher.py`: o serviço e as rotas.
- `core/services/sql.py`: `execute_returning_first` agora roda o SQL como está e monta o JSON no formato do PostgreSQL. Antes ele embrulhava o SQL numa CTE, como o SQL Connect faz. Isso também guarda o último sucesso e a última falha de SQL para o diagnóstico.
- Diagnóstico: os campos do painel continuam os mesmos. `render.nodeVersion` vem `null` e há `render.runtime = "django"` e `render.pythonVersion`. `render.apiUrl` vem de `RENDER_EXTERNAL_URL` (sem o endereço fixo da API Node).

**Defeito anterior corrigido no Django:** `DeleteTeacherCompetitionPeriod` sempre falha na API Node (500 `data-connect/query-error`). O SQL Connect embrulha `_executeReturningFirst` numa CTE, e o PostgreSQL não aceita um `WITH` com alteração dentro de outro `WITH`. O Django roda o mesmo SQL sem embrulhar, então a regra funciona como foi escrita: apaga rascunhos e períodos encerrados e recusa os demais com 409. Na API Node continua quebrado (`DECISION_REQUIRED`: reescrever a mutação em `mutations.gql` ou esperar a troca da rota para o Django).

**Fase 5, parte 2 (30/11/2026): Estúdio editorial.**

| Rota | Situação |
| --- | --- |
| `POST /api/actions/published-learning-content`, `published-activity-catalog` | portadas (criam o seed editorial na primeira chamada, como na API Node) |
| `POST /api/actions/teacher-studio-load`, `-create-draft`, `-save-draft`, `-submit-review`, `-publish` | portadas |
| `POST /api/actions/teacher-studio-create-research`, `-review-research` | portadas |
| `POST /api/actions/teacher-studio-upload-asset` | portada (Firebase Storage pelo firebase-admin, com os mesmos metadados e o mesmo link de download) |

Como foi feito:

- `core/engine/whatwg_url.py`: o parser de URL da especificação WHATWG (o `new URL()` do JavaScript). **Decisão: reimplementar exatamente.** O Estúdio grava no conteúdo a URL normalizada, então ela precisa sair idêntica. O porte segue a máquina de estados da especificação:
  - esquema e autoridade;
  - host: IPv4 em hexadecimal e octal, IPv6, domínios internacionais por UTS #46 e punycode (pacote `idna`, que já vinha com o firebase-admin);
  - porta padrão;
  - segmentos `.` e `..`;
  - conjuntos de codificação percentual de caminho, consulta e fragmento;
  - `searchParams`.
- `core/engine/editorial.py`: porte de `editorialValidation.js`, com o `trim` e o `length` (UTF-16) do JavaScript e a ordenação de texto do `sort()`.
- `core/engine/studio_files.py`: porte de `teacherStudioStorage.js`. Inclui a peculiaridade de `FILE_TYPES['constructor']` no JS: a extensão `.constructor` passa da checagem de formato e é recusada no MIME.
- `core/services/editorial_sql.py`: SQL de 8 operações, **copiado sem alteração** e gerado por script. As consultas e inserções tipadas usam o ORM, com a versão e o registro de auditoria na mesma transação.
- `core/services/studio.py`: porte de `editorialRepository.js` e `teacherStudio.js`. O seed editorial vem de `core/engine/data/editorial_seed.json`, gerado por `scripts/export_engine_data.mjs`.
- Novas variáveis: `FIREBASE_STORAGE_BUCKET` (a mesma da API Node).

Testes golden (saídas gravadas do JS):

- `test_url_golden.py`: 279 entradas de URL (`new URL`, `requireHttpsUrl` e `normalizeVideoEmbedUrl`), geradas por `scripts/generate_url_golden.mjs`.
- `test_editorial_golden.py`: 3.243 validações, 72 aprovações pedagógicas e 9 textos. Partem dos 9 conteúdos do seed com mutações sistemáticas e foram geradas por `scripts/generate_editorial_golden.mjs`.
- `test_studio_files_golden.py`: 44 arquivos (nomes, extensões, MIME, Base64, assinaturas). O envio vai para um bucket falso e o teste confere o caminho, os metadados e o link. Os casos são gerados por `scripts/generate_studio_files_golden.mjs`.
- Para conferir que os testes detectam diferenças, alterei de propósito o conjunto de codificação do caminho, a validação de punycode e o tratamento de tabulação: os testes falharam e voltaram ao normal depois.

Estrutura:

- `moneyrank/settings.py`: configuração por variáveis de ambiente (`DATABASE_URL`, `FIREBASE_*`, `TEACHER_EMAILS`, `ADMIN_EMAILS`, `FRONTEND_ORIGIN`, `DJANGO_SECRET_KEY`, `MONEYRANK_ENV`).
- `core/models.py`: as 22 tabelas.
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
- 85 testes no total depois da fase 4. `test_engine_golden.py` repete 328 casos gravados do motor JS por `scripts/generate_engine_golden.mjs`: montagem das fases 1 a 4, correção com respostas certas, erradas, intermediárias e inválidas, 8 missões completas da fase 3 e as atividades da oficina. Os sorteios usam um LCG exato nos dois lados. Para conferir que o teste detecta diferenças, troquei uma mensagem e o arredondamento de propósito: o teste falhou e depois voltou ao normal.
- `scripts/compare_phase4.py <uid-professor>`: dois alunos novos, um em cada API, recebem as mesmas sessões gravadas no banco (motor Python com semente fixa) e seguem o mesmo roteiro: trilha, envio certo e errado, repetição, missão da fase 3, erros, progresso, extrato e oficina. O início de sessão, que é sorteado, é comparado pela estrutura. Também testa o modo de teste do professor. Em 29/11/2026 os 68 casos deram iguais, depois da correção do defeito acima na API Node.
- 94 testes no total depois da fase 5, parte 1.
- `scripts/compare_phase5.py`: um professor novo em cada API passa pelo modo de teste, pelo diagnóstico e pelo ciclo de um período regular (criar, sobrepor, editar, mudar de status, encerrar, apagar). As janelas ficam em anos distantes para as duas execuções não se sobreporem. Em 30/11/2026 os 42 casos deram iguais, mais as 2 diferenças esperadas do defeito de `DeleteTeacherCompetitionPeriod`.
- 107 testes no total depois da fase 5; 108 depois da fase 6 (o novo confere as rotas do frontend).
- `scripts/compare_phase5_studio.py`: fotografa as 5 tabelas editoriais, roda o roteiro do Estúdio na API Node, restaura a foto e roda o mesmo roteiro na API Django. O roteiro cobre conteúdo publicado, rascunho, salvar com URLs para normalizar, revisão, publicação, aprovação pedagógica, pesquisa e arquivos recusados. No fim, restaura de novo. Também faz 4 leituras cruzadas do Estúdio inteiro pelas duas APIs ao mesmo tempo. Em 30/11/2026 os 39 passos e as 8 leituras cruzadas deram iguais, com os UUIDs no formato canônico. Arquivos aceitos não são enviados nesse teste porque a configuração local aponta para o bucket real.
- Observação: o PGlite do emulador às vezes recusa uma consulta (`idle in transaction`) quando várias conexões chegam juntas. Uma comparação que falha só por um 500 isolado deve ser repetida antes de investigar.
- Para regenerar os dados e os casos depois de mudar o motor JS: `node backend/django-api/scripts/export_engine_data.mjs` e `node backend/django-api/scripts/generate_engine_golden.mjs`.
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
| 4 | `/api/activity/sessions/*`, `/api/workshop/activities/*`, `/api/me/trail/*`, `/api/me/progress`, `/api/me/transactions` | **concluída em 29/11/2026** |
| 5 | `/api/actions/:action`, `/api/teacher/test-mode/*`, `/api/teacher/diagnostics`, Estúdio | **concluída em 30/11/2026** (períodos, modo de teste, diagnóstico e Estúdio editorial) |
| 6 | troca de dono do esquema | preparação **concluída em 30/11/2026** (veja abaixo); a troca em produção depende da sua decisão |

### Fase 6: troca de dono do esquema (preparação concluída em 30/11/2026)

**Esquema no Django**

- `core/migrations/baseline_schema.sql` é o DDL exato do esquema criado pelo SQL Connect. Ele tem a extensão `uuid-ossp`, 19 tipos enum, 22 tabelas, 263 colunas com os padrões, 40 restrições e 70 índices. É gerado do catálogo do PostgreSQL por `scripts/dump_schema.py`, que também confere se o DDL, aplicado num schema vazio, recria o mesmo esquema.
- `core/migrations/0001_baseline.py` é a migração de base. Ela leva o estado dos 22 modelos, e a operação `BaselineSchema` (`core/migration_ops.py`) cria o banco:
  - no PostgreSQL, pelo DDL de base;
  - nos testes (SQLite), pelos modelos.
  Ela não pode ser desfeita.
- Os modelos agora são `managed = True`, e a configuração `MONEYRANK_MANAGED_TABLES` foi removida. As colunas enum usam `PgEnumField`, com o nome do tipo do PostgreSQL, e `join_code` usa `FixedCharField` (`character(8)`). Com isso, as próximas migrações geradas pelo Django usam os tipos certos.
- `makemigrations --check` não aponta mudanças: o estado dos modelos é igual ao da migração.
- `scripts/check_schema_ownership.py` faz duas conferências no PostgreSQL. A primeira compara cada campo de cada modelo com a coluna do banco (nome, tipo, tamanho, nulidade), nos dois sentidos. A segunda roda `migrate` num schema vazio e compara a assinatura com a do schema `public`. Em 30/11/2026 as duas deram iguais. Ela aborta se o `migrate` criar qualquer tabela em `public`. Isso aconteceu uma vez durante o desenvolvimento, porque o PGlite ignora o `search_path` da conexão; as 8 tabelas vazias do Django criadas no emulador local foram removidas, e hoje o `search_path` é definido logo depois de conectar (`MONEYRANK_DB_SEARCH_PATH`, só para conferências locais).

**SQL Connect fora do navegador**

- O frontend não usa mais o SDK do SQL Connect. As duas funções que ainda o usavam (`registerPhaseAttempt` e `completePhaseActivity` em `studentDataService.js`) chamavam mutações bloqueadas para o navegador (`@auth(level: NO_ACCESS)`) e só eram usadas por `SimpleTrailActivity.jsx`, que nenhuma tela importava. Além disso, a produção já tinha `VITE_DATA_CONNECT_ENABLED=false`.
- Removidos:
  - as duas funções e `SimpleTrailActivity.jsx`;
  - `frontend/src/lib/dataConnectClient.js` e o SDK gerado (`frontend/src/lib/dataconnect-sdk/`);
  - o pacote `@money-rank/dataconnect`;
  - as variáveis `VITE_DATA_CONNECT_*` (exemplos de `.env`, `validate-production-env.mjs`, `render.yaml`);
  - a geração do SDK em `dataconnect/connector/connector.yaml`.
- O frontend passa no lint, no build e nos 13 testes.
- `core/tests/test_frontend_routes.py` lê todos os caminhos `/api/...` do frontend (40 hoje) e confere que cada um existe nas rotas do Django.

**Troca em produção (`DECISION_REQUIRED`: quando e onde hospedar)**

Nada disto foi feito: depende da sua decisão e mexe em produção.

1. Conferir o esquema de produção, só com leitura: `DATABASE_URL=<produção> python scripts/dump_schema.py --check`. Se divergir do DDL de base, gere de novo a partir da produção antes de continuar.
2. Publicar a API Django (por exemplo, um serviço Python no Render: `gunicorn moneyrank.wsgi`) com as variáveis do README, inclusive `FIREBASE_STORAGE_BUCKET`.
3. Registrar a migração de base como aplicada, sem rodar o DDL: `python manage.py migrate core 0001 --fake`. Depois, `python manage.py migrate`, que cria as tabelas `django_*` e `auth_*` do próprio Django.
4. Apontar `VITE_API_URL` do site para a API Django. Todas as rotas usadas pelo site já existem nela. Como as duas APIs usam o mesmo banco e o mesmo esquema, voltar é só apontar `VITE_API_URL` de novo para a API Node.
5. Depois de um período de observação, desligar a API Node e o serviço SQL Connect. A partir daí, mudanças no esquema passam a ser migrações do Django, e `dataconnect/` vira histórico.

Até o passo 5, não rode `migrate` no banco de produção fora desta sequência. Também não mude o esquema pelo SQL Connect sem gerar de novo o DDL de base (`scripts/dump_schema.py`) e conferir com `scripts/check_schema_ownership.py`.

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
- **Proxy de rotas:** deixou de ser necessário. Todas as rotas usadas pelo site estão no Django, e a troca pode ser feita só pela `VITE_API_URL` (fase 6).
- **Acesso do Power BI ao Cloud SQL:** IP público com redes autorizadas ou gateway com o Cloud SQL Auth Proxy. Tem custo e impacto de segurança, então a escolha é sua.
- **Data da troca em produção e do desligamento da API Node e do SQL Connect** (passos 2 a 5 da fase 6). O navegador já não usa o SQL Connect.
- **Defeito anterior de `DeleteTeacherCompetitionPeriod`:** corrigido no Django (fase 5); na API Node, reescrever a mutação ou esperar a troca da rota.
