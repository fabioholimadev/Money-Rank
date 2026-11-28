# Administração, escolas, oficinas independentes e redesign dourado

**Branch:** `feat/admin-escolas-redesign` (criada a partir de `feat/oficina-ciencia-delas-redesign`)
**Data:** 28/11/2026

## 1. O que mudou

### 1.1 Identidade visual (dourado e preto)

- Logos oficiais em `frontend/public/brand/`:
  - `money-rank-seal.png` / `money-rank-seal-192.png`: selo circular com a capivara, fundo transparente;
  - `money-rank-wordmark-light.png`: logotipo horizontal para fundo claro;
  - `money-rank-wordmark-dark.png`: o mesmo logotipo com os traços em creme, para fundo escuro;
  - `favicon-64.png`.
- Tema com **modo escuro (padrão da marca) e modo claro**, alternados pelo botão de sol/lua. A escolha fica salva no navegador; na primeira visita vale a preferência do sistema.
- Todas as cores dos componentes passaram a usar os tokens `--mr-*` de `frontend/src/index.css`. O dourado foi suavizado (`#d9a832` no escuro, `#d4a22a` no claro). Textos dourados usam `--mr-accent-ink`, que tem contraste suficiente no fundo creme.
- Regra para código novo: **não usar cores fixas**. Use `bg-(--mr-surface)`, `text-(--mr-text)`, `text-(--mr-accent-ink)` e os demais tokens.

### 1.2 Landing page

Reorganizada em: hero com o selo, Como funciona, Conteúdos, Para escolas (estudantes, professores e escolas), Trajetória com Pesquisa e fundamento, Equipe, Perguntas frequentes e chamada final. O conteúdo factual anterior foi mantido.

**Fotos da equipe:** coloque os arquivos em `frontend/public/landing/equipe/` com os nomes `syllas.webp`, `fabio-de-lima.webp`, `maria-vitoria.webp`, `diogenes-melo.webp`, `laura-nislyne.webp`, `gabriel-holanda.webp` e `vitor-gabriel.webp`. Enquanto um arquivo não existir, o cartão mostra as iniciais.

### 1.3 Área do professor em abas laterais

| Aba | Rota | Conteúdo |
| --- | --- | --- |
| Visão geral | `/professor` | indicadores, comparação entre turmas e exportação CSV |
| Alunos | `/professor/alunos` | tabela com busca, filtro por turma e ordenação |
| Atividades | `/professor/atividades` | dificuldade por fase, da mais difícil para a mais fácil |
| Oficinas | `/professor/oficinas` | lista, criação e gestão de oficinas |
| Períodos | `/professor/periodos` | períodos das turmas regulares |
| Estúdio de conteúdo | `/professor/estudio` | já existia; agora aparece no menu |
| Visão do aluno | `/professor/visao-aluno` | já existia |
| Sistema e testes | `/professor/sistema` | diagnóstico da API e modo de teste |

O período regular selecionado vale para Visão geral, Alunos e Atividades (`TeacherWorkspaceContext`). No celular, a barra inferior mostra quatro atalhos e o botão de menu abre todas as abas.

### 1.4 Oficinas separadas do fluxo normal

- "Nova oficina" cria uma **oficina independente** com período próprio (escopo `WORKSHOP`): começa agora ou fica agendada, e termina na data escolhida.
- Períodos de oficina **não disputam** a linha do tempo regular: podem coincidir com o período das turmas regulares e com oficinas de outras escolas. Eles também não aparecem na aba Períodos.
- Cada oficina tem a própria página (`/professor/oficinas/:id`) com equipes, QR Codes, ativar, pausar e encerrar, resultados, ranking e CSV.
- Oficinas antigas, ligadas a períodos regulares, continuam funcionando e aparecem marcadas como "formato antigo".
- O professor vê as oficinas que criou e as das escolas às quais está vinculado.

### 1.5 Conta ADMIN: escolas → professores → alunos

- Administrador = e-mail em `ADMIN_EMAILS` (variável da API) ou `users.is_admin = true`. O sinalizador é independente do papel: um professor também pode ser admin.
- Rotas: `/admin` (árvore escola → professores → dependentes), `/admin/escolas`, `/admin/professores`, `/admin/alunos` e `/admin/oficinas`.
- **Professores** são adicionados pelo e-mail Google e por escola. Quem já tem perfil é promovido na hora; quem ainda não entrou fica com convite pendente e recebe o papel `TEACHER` ao completar o perfil.
- **Dependentes de um professor** são os alunos que entraram em oficinas criadas por ele. Alunos da escola sem oficina aparecem como "sem professor responsável".
- Aluno que entra numa oficina recebe automaticamente a escola dela, se ainda não tiver uma. O admin pode ajustar qualquer vínculo.
- E-mails de alunos nunca são exibidos; os de professores e admins, sim.

## 2. Banco de dados (SQL Connect)

Mudanças no esquema (`dataconnect/schema/schema.gql`):

- nova tabela `schools` (nome único, cidade, UF, ativa);
- nova tabela `school_staff_invites` (convites de professor por e-mail);
- `users.school_id` e `users.is_admin`;
- `workshop_events.school_id`;
- `competition_periods.scope` (`REGULAR` | `WORKSHOP`, padrão `REGULAR`).

Operações regulares filtradas por `scope = 'REGULAR'`: lista do aluno, lista do professor, atribuição de pontos das atividades regulares, sobreposição e regra de um só período ativo.

Operações novas: `GetUserAccess`, `GetAdminOverview`, `GetStaffInviteStatus`, `CreateWorkshopCompetitionPeriod`, `SetUserAdminFlag`, `AcceptPendingStaffInvite`, `AdminCreateSchool`, `AdminUpdateSchool`, `AdminAssignTeacher`, `AdminRevokeTeacher`, `AdminDeleteStaffInvite`, `AdminSetUserSchool` e `AssignStudentSchoolFromWorkshop`.

**Produção:** o emulador aplica a migração sozinho. No serviço real, antes de publicar a API, rode:

```powershell
npx -y firebase-tools@15.30.0 dataconnect:sql:diff --project money-rank
npx -y firebase-tools@15.30.0 dataconnect:sql:migrate --project money-rank
npx -y firebase-tools@15.30.0 deploy --only dataconnect --project money-rank
```

As colunas novas têm padrão ou aceitam nulo, então os dados existentes são preservados.

## 3. API (`backend/render-api`)

- `admin.mjs`: validações e montagem da árvore, com testes em `test/admin.test.mjs`.
- `requireTeacher` aceita `TEACHER_EMAILS` **ou** papel `TEACHER` no banco, com cache de 30 s. Se o banco não responder, o acesso é negado (falha fechada).
- `requireAdmin` aceita `ADMIN_EMAILS` **ou** `is_admin`.
- Novas rotas: `POST /api/teacher/workshops/standalone`, `GET /api/admin/overview`, `POST/PUT /api/admin/schools`, `POST/DELETE /api/admin/teachers`, `DELETE /api/admin/invites/:id` e `PUT /api/admin/users/:uid/school`.
- Nova variável: `ADMIN_EMAILS` (lista separada por vírgulas). **Adicione-a no Render** antes do deploy.

## 4. Docker

`docker-compose.yml` sobe o banco (emulador SQL Connect), a API e o site:

```powershell
docker compose up -d
docker compose logs -f api
docker compose down
```

Endereços: site em http://localhost:5173, API em http://localhost:8080 e banco em localhost:9399. Os dados do banco ficam no volume `dataconnect-data`, separados do emulador nativo. Os `node_modules` do Linux ficam em volumes e não se misturam com os do Windows.

> Em 28/11/2026 o Docker Desktop desta máquina não iniciou: o backend travava ao recriar os sockets em `AppData\Local\Docker\run`. As pastas `run` e `docker-secrets-engine` foram renomeadas com o sufixo `-antigo-20261128` na tentativa de destravar, sem sucesso. Reinicie o Windows ou use **Docker Desktop → Troubleshoot → Reset to factory defaults** e depois rode `docker compose up -d`. O arquivo foi validado com `docker compose config`, mas ainda não foi executado.

## 5. Testes executados

- `node --test backend/render-api/test/*.test.mjs`: 21 testes passando.
- `node scripts/test-role-access.mjs`: aluno, professor e admin.
- `node scripts/test-admin-workshop-flow.mjs`: fluxo ponta a ponta no emulador (escola, promoção, convite, oficina independente, equipe, aluno dependente, convite aceito, período regular coexistindo com a oficina, revogação).
- `pnpm exec eslint src` e `vite build` no frontend.
- Conferência visual da landing e do login nos modos claro e escuro.

**Não verificado:** as telas logadas (professor e admin) não foram abertas no navegador, porque exigem login Google. Teste local: com o `ADMIN_EMAILS` configurado em `backend/render-api/.env.local`, entre com a conta e complete o perfil.

## 6. Pendências e decisões

- `DECISION_REQUIRED`: o painel **regular** do professor ainda mostra todos os alunos regulares (piloto 3º DSA/3º DSB), sem filtrar pela escola do professor. Ao atender mais de uma escola com turmas regulares, é preciso decidir como as turmas se vinculam à escola.
- `DECISION_REQUIRED`: "dependente de um professor" foi definido como participante de uma oficina criada por ele. Se a escola quiser vincular alunos regulares a professores específicos, será preciso uma tabela de vínculo professor–turma.
- **Defeito anterior (não introduzido nesta branch):** `DeleteTeacherCompetitionPeriod` falha no emulador com `WITH clause containing a data-modifying statement must be at the top level`. O SQL Connect envolve o comando num CTE, e um `WITH` com escrita aninhado é recusado pelo PostgreSQL. A falha também deixa a conexão do emulador presa até a próxima requisição. Apagar período pela interface provavelmente falha do mesmo jeito; corrigir reescrevendo a operação como `_execute` de raiz única, como foi feito em `AcceptPendingStaffInvite`.
- O `.env.local` da API ainda contém `GEMINI_API_KEY` e `GEMINI_MODEL`, que o guia manda remover.
