# Money Rank: o que falta para publicar tudo (passagem para o ChatGPT)

Escrito em 30/11/2026. Quem for continuar tem acesso ao repositório `fabioholimadev/Money-Rank`.

## 0. Instruções para o assistente

- Responda em português, em passos pequenos. Quem executa é o dono do projeto; diga onde clicar ou qual comando rodar (Windows, PowerShell) e confira o resultado de cada passo antes do próximo.
- Há uma **apresentação marcada**. Faça primeiro o **Plano A** (demonstração funcionando). Só depois o **Plano B** (conta definitiva e migração dos dados).
- Nunca peça que chaves, senhas, tokens ou arquivos com dados de alunos sejam colados na conversa. Segredos vão direto no painel do Render ou do Google. Nada disso entra no Git.
- Antes de apagar, sobrescrever ou contratar algo pago, confirme.
- Não invente regras de pontuação ou de jogo: o código é a referência.
- Leia: este arquivo, `docs/MIGRACAO_DJANGO_POWER_BI.md`, `docs/ADMIN_ESCOLAS_OFICINAS_REDESIGN.md`, `backend/django-api/README.md` e `render.yaml`.

## 1. Situação atual

| Peça | Onde | Estado em 30/11/2026 |
| --- | --- | --- |
| Site (`money-rank-web`, estático) | https://money-rank-frontend.onrender.com | **Visual novo publicado** (commit `fcaf5f7`). Página inicial conferida, sem erros no console. Telas com dados não funcionam. |
| API Node (`money-rank-api`) | https://money-rank-wb1h.onrender.com | No ar, versão de 20/10. `/healthz` 200; `/readyz` **500** (banco suspenso). Não tem as rotas novas. |
| API Django (`backend/django-api`) | **ainda não criada no Render** | Código completo, com todas as rotas que o site usa. |
| Banco | Cloud SQL `money-rank:southamerica-east1:money-rank-sql`, banco `money-rank-db` | **SUSPENDED** (fim do teste grátis de 90 dias do SQL Connect). |
| Login | Firebase Auth, projeto `money-rank` (Google) | Deve continuar funcionando; não depende do banco. Conferir. |

Render: workspace `My Workspace` (`tea-d82bcnhj2pic739mmoa0`). Serviços: web `srv-d8ej8g8g4nts73a12d1g`, API Node `srv-d8ej5gernols73abpa9g`. Os dois publicam da branch `feat/oficina-ciencia-delas-redesign`, com **deploy automático desligado**.

Branches: o desenvolvimento está em `feat/django-api`. Em 30/11 a branch de produção foi avançada (fast-forward) até o mesmo código. Para publicar mudanças novas, envie o commit para as duas e dispare o deploy manual no Render.

Voltar o site à versão anterior, se preciso: Render → `money-rank-web` → Deploys → deploy do commit `f9c0c9c` → Rollback.

## 2. O que já está feito no código

- Redesign dourado/preto com tema claro e escuro; área do professor em abas; admin com escolas, professores e alunos; oficinas independentes.
- API Django com perfil, admin, períodos, ranking, painel, exportação Excel, oficinas, atividades, trilha, extrato, modo de teste, diagnóstico e Estúdio editorial. Equivalência com a API Node verificada por testes e scripts de comparação.
- O navegador não usa mais o SQL Connect: só a API.
- Migração `core/migrations/0001_baseline.py`, que cria num PostgreSQL vazio o esquema completo.
- Comando `python manage.py seed_initial_data`: configuração da economia e os 140 itens do banco pedagógico. Pode ser repetido. Testado num schema vazio do PostgreSQL local.
- `docker/start.sh`: com `MIGRATE_ON_START=true`, roda `migrate` e `seed_initial_data` ao iniciar (o plano grátis do Render não tem terminal). Com `CLOUD_SQL_INSTANCE`, usa o Cloud SQL Auth Proxy; **sem** ela, usa direto a `DATABASE_URL`.
- O conteúdo do Estúdio é criado sozinho na primeira vez que alguém abre uma atividade ou o Estúdio.

Ainda **não** foi testado: a imagem Docker da API Django construída e rodando no Render; envio de arquivo aceito até o Storage; Docker local (o Docker Desktop do PC trava).

## 3. Plano A: demonstração funcionando (sem pagar, sem Google Cloud SQL)

Usa o login do projeto Firebase atual e um PostgreSQL grátis do Render. O banco começa vazio.

### A1. Criar o banco
Render → New → Postgres. Nome `money-rank-db-demo`, região **Oregon**, plano **Free**. Copie a **Internal Database URL** (vai direto no passo A2; não cole no chat).
Atenção: o banco grátis expira em 30 dias e o Render limita a um banco grátis por workspace (confira se já existe outro).

### A2. Criar o serviço da API Django
Render → New → Web Service → repositório `fabioholimadev/Money-Rank`.

| Campo | Valor |
| --- | --- |
| Name | `money-rank-api-django` |
| Branch | `feat/django-api` |
| Region | Oregon (a mesma do banco) |
| Runtime | Docker |
| Root Directory | (vazio) |
| Dockerfile Path | `./backend/django-api/Dockerfile` |
| Docker Build Context | `./backend/django-api` |
| Plan | Free |
| Health Check Path | `/healthz` |

Variáveis de ambiente:

| Variável | Valor |
| --- | --- |
| `MONEYRANK_ENV` | `production` |
| `DJANGO_SECRET_KEY` | botão **Generate** (ou texto aleatório longo) |
| `DATABASE_URL` | Internal Database URL do passo A1 |
| `MIGRATE_ON_START` | `true` |
| `FRONTEND_ORIGIN` | `https://money-rank-frontend.onrender.com` |
| `ADMIN_EMAILS` | e-mail Google de quem vai administrar (hoje está no `render.yaml`) |
| `TEACHER_EMAILS` | e-mails Google dos professores, separados por vírgula |
| `FIREBASE_PROJECT_ID` | `money-rank` |
| `FIREBASE_CLIENT_EMAIL` | copiar do serviço `money-rank-api` (aba Environment) |
| `FIREBASE_PRIVATE_KEY` | copiar do serviço `money-rank-api` (aba Environment) |
| `FIREBASE_STORAGE_BUCKET` | `money-rank.firebasestorage.app` |
| `WEB_CONCURRENCY` | `1` (o plano grátis tem pouca memória) |

**Não** defina `CLOUD_SQL_INSTANCE` neste plano. Não use o bloco do Django do `render.yaml` como está: ele foi escrito para o Cloud SQL (se quiser usar Blueprint, troque as variáveis `CLOUD_SQL_*` por `DATABASE_URL` e `MIGRATE_ON_START`).

### A3. Conferir a API
- `https://<endereço-do-serviço>/healthz` → `{"ok": true, ...}`
- `https://<endereço-do-serviço>/readyz` → `"ok": true`, `"activeItems": 140`
- Se falhar, leia os Logs do serviço. Causas prováveis: chave privada colada com aspas ou quebras erradas; `DATABASE_URL` errada; erro no `migrate`.

### A4. Ligar o site à API nova
Render → `money-rank-web` → Environment:
- `VITE_API_URL` = endereço do serviço Django, **sem barra no final**.
- `VITE_RECAPTCHA_ENTERPRISE_SITE_KEY` precisa estar preenchida. Sem ela o site lança erro antes de qualquer chamada à API.

Depois: Manual Deploy → Deploy latest commit (a variável só vale após novo build).

### A5. Conferir App Check e login
- Firebase → Authentication → Sign-in method: Google ativado; Settings → Authorized domains com `money-rank-frontend.onrender.com`.
- Firebase → App Check: app Web registrado com reCAPTCHA Enterprise, e o domínio `money-rank-frontend.onrender.com` liberado na chave.
- Em produção a API Django **sempre** exige App Check. Erros `missing_app_check` ou `invalid_app_check` indicam este passo.
- Se a ativação do plano ou o fim do teste tiver afetado o reCAPTCHA, a saída é o App Check do Plano B (projeto novo).

### A6. Roteiro de teste (fazer na véspera e repetir antes de apresentar)
1. Entrar com o e-mail admin, completar o perfil → aparece a área de admin.
2. Criar uma escola; cadastrar um professor pelo e-mail.
3. Entrar como professor: criar um período e ativá-lo (a janela precisa incluir o horário atual).
4. Criar uma oficina independente e uma equipe; abrir o QR.
5. Entrar como aluno (outra conta Google) pelo link da equipe.
6. Aluno: Passo 0, conteúdo, atividade; conferir moedas, ranking e extrato.
7. Aluno: uma atividade da oficina; conferir o ranking da oficina.
8. Professor: painel e exportação Excel.
9. Estúdio: abrir, criar rascunho (o envio de arquivo depende do Storage).

No dia: abrir o site e `/healthz` 5 minutos antes (o plano grátis dorme e a primeira chamada demora até 1 minuto). Tenha contas de teste prontas e capturas de tela de reserva.

### Se o Plano A falhar
A página inicial funciona sem banco. Para demonstrar o restante no computador: `docs/COMO_RODAR_LOCALMENTE.md` e `scripts/start-local-emulators.ps1` (emulador do banco), API Django com `DATABASE_URL=postgresql://postgres@127.0.0.1:5432/money-rank-db` e `APP_CHECK_ENFORCEMENT=false`, frontend com `pnpm exec vite`.

## 4. Plano B: conta definitiva e migração dos dados

### B0. Decidir (perguntar ao dono)
1. Criar **outra conta/projeto Firebase** ou manter `money-rank`?
2. Onde fica o banco definitivo: PostgreSQL do Render (pago), Cloud SQL novo, ou outro provedor? O Django funciona com qualquer PostgreSQL; **o SQL Connect não é mais necessário**.
3. Os dados antigos precisam ser levados? Se sim, o passo B1 é **urgente**.

Prazo: pela documentação do Firebase, a instância do teste é suspensa aos 90 dias, há cerca de 30 dias de carência, depois é arquivada e mais tarde apagada. Confirme a data no console e confira os preços atuais em https://firebase.google.com/docs/sql-connect/pricing .

### B1. Salvar os dados antigos (antes de qualquer outra coisa)
1. No projeto antigo, ativar o faturamento e reativar a instância (console → SQL). Se não voltar, abrir o suporte do Google Cloud. Uma tentativa de upgrade em 30/11 não religou a instância; conferir se o faturamento ficou de fato ativo.
2. Exportar o banco `money-rank-db`. Opções:
   - Console → SQL → instância → **Export** → SQL → para um bucket; ou
   - Cloud SQL Auth Proxy + `pg_dump` (cliente de versão igual ou maior que a do servidor).
3. Para o `pg_dump`, gere dados separados do esquema:
   `pg_dump --data-only --schema=public --column-inserts -f money-rank-dados.sql <conexão>`
   Se faltar permissão, o usuário precisa receber o papel dono das tabelas criado pelo SQL Connect (confira o nome em `\du`, algo como `firebaseowner_money-rank-db_public`).
4. Guardar também o esquema: `pg_dump --schema-only ... -f money-rank-esquema.sql`.
5. Anotar contagens por tabela (`select count(*) ...`) para conferir depois.
6. Exportar os usuários do login (funciona mesmo com o banco suspenso):
   `firebase auth:export usuarios.json --format=json --project money-rank`
7. Baixar os arquivos do Estúdio, se existirem: `gcloud storage cp -r gs://money-rank.firebasestorage.app/teacher-studio ./backup-storage`
8. **Esses arquivos têm dados pessoais de alunos.** Guardar fora do repositório, em local protegido; não enviar por chat nem para o Git.
9. Depois de exportar, decidir se desliga a instância antiga para não gerar cobrança.

### B2. Criar o projeto Firebase novo (se for o caso)
1. Criar projeto; adicionar app Web.
2. Authentication → ativar Google; adicionar `money-rank-frontend.onrender.com` e `localhost` aos domínios autorizados.
3. Storage: criar o bucket (projetos novos podem exigir o plano Blaze). Publicar `storage.rules`: `firebase deploy --only storage --project <novo>`.
4. App Check: criar chave reCAPTCHA Enterprise para o domínio do site e registrar o app Web.
5. Conta de serviço: Configurações do projeto → Contas de serviço → gerar chave. Usar `client_email` e `private_key` só no painel do Render.
6. **Importar os usuários antes de qualquer pessoa entrar no projeto novo**, para manter os mesmos UIDs (o banco usa o UID como chave):
   `firebase auth:import usuarios.json --project <novo>`
   O app usa só login Google; se houver contas com senha, o import precisa dos parâmetros de hash do projeto antigo. Conferir depois que um usuário conhecido manteve o UID.

Trocar no código (e publicar):

| Arquivo | O que mudar |
| --- | --- |
| `frontend/src/lib/firebaseConfig.js` | todo o objeto `firebaseConfig` |
| `.firebaserc` | projeto padrão |
| `render.yaml` | `FIREBASE_PROJECT_ID` e `FIREBASE_STORAGE_BUCKET` |

Os demais `money-rank` fixos estão em scripts e testes da API Node antiga e nos casos de teste; não afetam a API Django. `docker-compose.yml` e `scripts/` locais usam o nome do projeto antigo no emulador.

No Render: variáveis `FIREBASE_*` do serviço Django; `VITE_RECAPTCHA_ENTERPRISE_SITE_KEY` do site; novo deploy dos dois.

### B3. Criar o banco definitivo e restaurar os dados
1. Criar o PostgreSQL vazio (versão 15 ou mais nova) com permissão para a extensão `uuid-ossp`.
2. Criar o esquema: `python manage.py migrate` (pasta `backend/django-api`, `DATABASE_URL` do banco novo) ou subir o serviço com `MIGRATE_ON_START=true` e depois **mudar para `false`** antes de restaurar.
3. Conferir diferenças entre o esquema antigo e o novo. O de produção é anterior a algumas mudanças: faltam nele `schools`, `school_staff_invites`, `users.is_admin`, `users.school_id`, `competition_periods.scope` e `workshop_events.school_id`. As colunas novas têm valor padrão ou aceitam nulo, então um dump com nomes de colunas carrega. Comparar `money-rank-esquema.sql` com `core/migrations/baseline_schema.sql` e tratar qualquer outra diferença.
4. Antes de restaurar, esvaziar o que a carga inicial ou o uso de demonstração tenham criado (**só no banco novo**):
   `TRUNCATE users, schools, pedagogical_items, pedagogical_bank_loads, economy_config, learning_module_versions, activity_definition_versions, research_reviews, content_assets, editorial_audit_log, competition_periods, load_test_runs, test_runs CASCADE;`
   O `CASCADE` apaga também as tabelas dependentes. Confirme duas vezes qual é o banco da conexão.
5. Restaurar numa transação única:
   `psql "<banco novo>" -v ON_ERROR_STOP=1 --single-transaction -f money-rank-dados.sql`
   Se houver erro de ordem de chaves estrangeiras, ajustar a ordem das tabelas e repetir (a transação é desfeita sozinha).
6. Completar o que faltar: `python manage.py seed_initial_data`.
7. Conferir as contagens do B1 e testar um aluno antigo (pontos, progresso, ranking).
8. Se mudou o bucket: copiar os arquivos (`gcloud storage cp -r`, mantendo os metadados) e trocar o endereço antigo pelo novo em `content_assets.url` e nas URLs dentro de `payload` de `learning_module_versions` e `activity_definition_versions`. Fazer em transação e conferir antes de confirmar.

### B4. Se o banco definitivo for Cloud SQL
O `render.yaml` já descreve isso: `CLOUD_SQL_INSTANCE=<projeto>:<região>:<instância>`, `CLOUD_SQL_DATABASE`, e uma das duas:
- `CLOUD_SQL_IAM_AUTH=true`: conta de serviço com os papéis **Cloud SQL Client** e **Cloud SQL Instance User**, usuário IAM criado no banco e com permissão nas tabelas (e dono delas, se for rodar `migrate`);
- `CLOUD_SQL_IAM_AUTH=false`: `DATABASE_URL=postgresql://usuario:senha@127.0.0.1:5432/banco`.

Em um banco **já criado pelo SQL Connect** (reaproveitar o antigo), não use `MIGRATE_ON_START`. Rode: `python scripts/dump_schema.py --check`, depois `python manage.py migrate core 0001 --fake` e `python manage.py migrate`. Se o esquema divergir, aplicar as mudanças que faltam antes do `--fake`.

### B5. Encerrar o antigo (só depois de alguns dias estável)
Suspender o serviço `money-rank-api` (Node) no Render; desligar o SQL Connect e a instância antiga; atualizar `render.yaml` e a documentação; fazer merge de `feat/django-api` na `main`.

### B6. Power BI (opcional)
`backend/django-api/powerbi/analytics_views.sql` cria 9 views no schema `analytics` (instruções do usuário só de leitura no topo). O banco precisa aceitar conexão externa com SSL (ou usar gateway de dados). Power BI Desktop é gratuito; publicar e compartilhar online pede licença Pro (US$ 14 por usuário/mês no preço de tabela dos EUA em 11/2026).

## 5. Pendências do produto
- Fotos da equipe na página inicial: `frontend/public/landing/equipe/*.webp`.
- Revisar textos e fluxos no visual novo, no celular e nos dois temas.
- Envio de arquivo do Estúdio: testar com o bucket real.
- Docker Desktop local trava (reiniciar o PC ou reinstalar).
- Na API Node antiga, apagar período sempre falha; no Django funciona.
- Estudos pedidos e ainda não feitos: teste de carga do back-end, código legado, melhorias nas atividades e na coleta de dados dos alunos.
- E-mails de admin e professor estão escritos no `render.yaml`; avaliar mover para variáveis só no painel.

## 6. Comandos de verificação

```powershell
cd backend\django-api
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python manage.py test --settings=moneyrank.test_settings
```

```powershell
cd frontend
npm ci
npm run lint
npm run build
```

Referência: 108 testes no Django; o frontend usa Node 22.
