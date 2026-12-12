# Escolas, ranking por temporada e acesso ao jogo (API Django)

Escrito em 11/12/2026. Migração `core/migrations/0002_escolas_turmas_ranking_produtos.py`. Rotas em `core/views_school.py`, regras em `core/services/school.py` e `core/services/entitlements.py`, testes em `core/tests/test_school.py`.

## Regras do produto (definidas por Fabio em 11/12/2026)

- Papéis: admin, escolas, professores e alunos. O admin cuida das trilhas, que são fixas. O professor cria oficinas no Estúdio, acompanha os alunos e gerencia as oficinas.
- **O ranking é por escola.** Os alunos e as turmas da mesma escola competem entre si.
- A escola define a duração do ranking (semana, mês, trimestre ou outro período) e como premia os alunos.
- **As oficinas têm competição própria** e não entram no ranking da escola.
- O acesso ao sistema e o acesso ao jogo são produtos separados (modelo de negócios em definição).

## O que foi feito

| Peça | Como funciona |
| --- | --- |
| Turmas (`school_classes`) | Cadastro da escola (nome, série, turno, ativa). O aluno escolhe a turma da própria escola (`users.school_class_id`). O enum antigo `class_group` (3º DS A/B) continua por compatibilidade com as telas atuais. |
| Temporadas (`school_ranking_seasons`) | Duração `WEEKLY`, `MONTHLY`, `QUARTERLY` ou `CUSTOM` (até 200 dias). Semana, mês e trimestre começam à meia-noite de Fortaleza. Status `DRAFT`, `ACTIVE`, `CLOSED`. Só uma temporada ativa por vez em cada intervalo. "Próxima temporada" cria a seguinte com a mesma duração, pontuação e prêmios. |
| Prêmios | Lista definida pela escola: alvo (`STUDENT` ou `CLASS`), posição e descrição. |
| Pontuação da turma | `TOTAL` (soma) ou `AVERAGE` (média por aluno cadastrado, para turmas de tamanhos diferentes). Escolha da escola. |
| Pontos | Moedas positivas ganhas na janela da temporada, sem dados de teste e sem moedas de oficina. Empates usam a mesma posição (como o `DENSE_RANK` do ranking antigo). |
| Encerramento | Ao encerrar, o resultado é fotografado (`final_standings`): o histórico não muda depois. |
| Painel do professor | `GET /api/schools/:id/students`: cada aluno com turma, fase atual, fases concluídas, tentativas, acertos, moedas, pontos na temporada, sequência e última atividade. Filtro por turma. |
| Acesso aos produtos (`product_entitlements`) | Concessão de `SYSTEM` ou `GAME` para a escola inteira ou para uma pessoa, com plano e validade. Por enquanto o sistema fica aberto a todos e o jogo só aparece com concessão ativa. |
| Vínculo com o jogo (`game_links`) | Tabela reservada: liga a conta do sistema ao jogador do jogo e guarda o estado que o jogo devolver. Nenhuma rota usa ainda. |
| Power BI | Views novas `dim_school_classes`, `dim_ranking_seasons` e `fact_season_points` (mesma regra do ranking da API, conferido com 30 alunos aleatórios). `dim_students` ganhou a turma; `fact_coin_transactions` ganhou escola, turma e `is_workshop`. Em 12/12, `dim_student_consent` (aceite do termo LGPD por aluno, sem nome do responsável). |

Quem administra a escola: o admin do sistema ou um professor vinculado àquela escola (`users.school_id`).

## Rotas

Escola (admin ou professor da escola):

| Rota | Uso |
| --- | --- |
| `GET`/`POST /api/schools/:schoolId/classes` | listar (`?includeInactive=true`) e criar turma |
| `PUT /api/schools/:schoolId/classes/:classId` | editar ou desativar (`active: false`) |
| `GET`/`POST /api/schools/:schoolId/seasons` | listar e criar temporada (`activate: true` cria já ativa) |
| `PUT`/`DELETE /api/schools/:schoolId/seasons/:seasonId` | editar; apagar só rascunho |
| `POST .../seasons/:seasonId/status` | `{"status": "ACTIVE" \| "CLOSED"}` |
| `POST .../seasons/:seasonId/next` | criar a próxima temporada (rascunho) |
| `GET .../seasons/:seasonId/ranking` | ranking completo (com UID, até 500 alunos) |
| `GET /api/schools/:schoolId/students` | painel por aluno (`?classId=`) |
| `GET /api/schools/:schoolId/analytics` | números do painel pixelado (`?days=7\|30\|90&classId=`): KPIs com o período anterior, série diária, funil da trilha, calendário de 26 semanas, turmas e atividade recente |

Aluno: `GET`/`PUT /api/me/school` (ver e escolher a turma), `GET /api/me/school-ranking` (temporada atual, ranking de turmas e alunos, prêmios e a própria posição), `GET /api/me/access` (`system`, `game`).

Admin: `GET`/`POST /api/admin/entitlements`, `POST /api/admin/entitlements/:id/end`.

Exemplo de temporada mensal com prêmios:

```json
POST /api/schools/<id>/seasons
{
  "cadence": "MONTHLY",
  "startsAt": "2027-02-01",
  "classScoring": "AVERAGE",
  "activate": true,
  "prizes": [
    {"target": "CLASS", "position": 1, "description": "Passeio da turma"},
    {"target": "STUDENT", "position": 1, "description": "Vale-livro"}
  ]
}
```

## Painel pixelado da escola (frontend)

Página `/professor/escola` (`frontend/src/pages/teacher/TeacherSchoolPanel.jsx`), com o componente `frontend/src/components/ui/pixel-school-dashboard.jsx`. Inspirado no "Creator Dashboard" (KPIs com o período anterior, gráfico com o período anterior tracejado, funil, calendário, feed e tabela ordenável), com o visual pixelado do Money Rank: céu, nuvens, corações e raios, gramado com flores e a capivara, tudo desenhado em SVG no próprio código. Fonte dos títulos: Pixelify Sans (`@fontsource/pixelify-sans`, licença OFL). Sem escola vinculada, mostra dados de exemplo (`pixel-school-dashboard-demo.js`).

O site usa JSX (sem TypeScript) e Tailwind 4; não usa shadcn. O componente foi escrito em JSX com CSS próprio, sem depender de shadcn. A pasta `src/components/ui` já existia.

Power BI e este painel: o Power BI faz bem KPIs, linhas com período anterior, funil, matriz com cores (calendário) e tabelas, a partir das views do schema `analytics`, mas não reproduz o visual pixelado, as animações e a capivara (seria preciso um visual personalizado). Sugestão: este painel para professores dentro do sistema; o Power BI para a análise da pesquisa e da gestão.

## Ainda não feito

- Telas no frontend: feitas em 11/12 (`/professor/turmas` para turmas e temporadas; cartão "Ranking da escola" no topo de `/ranking` para o aluno escolher a turma e ver a temporada). Admin: `/admin/acessos` para liberar e encerrar o acesso ao sistema ou ao jogo por escola ou pessoa.
- Trilhas editáveis pelo admin: hoje as trilhas vêm do banco pedagógico carregado por `seed_initial_data`, e o Estúdio editorial é usado por professores.
- Integração real com o jogo (autenticação do jogo, envio de resultados): depende do modelo de negócios.
- O ranking global antigo (`/api/ranking`) continua igual, para as telas atuais.
