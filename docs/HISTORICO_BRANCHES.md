# Histórico das branches antigas

Em 11/12/2026 a `main` passou a ter o sistema atual (PR #6) e foi criada a `producao`, que o Render publica. As branches abaixo podem ser apagadas para limpar o repositório. **Nada se perde**: o último commit de cada uma já faz parte do histórico da `main`, exceto o da `feat/landing-trajetoria-diario`, que fica guardada.

Para recuperar uma branch apagada, use o commit da tabela:

```bash
git fetch origin
git checkout -b <nome> <commit>
```

## Branches que ficaram

| Branch | Uso |
| --- | --- |
| `main` | Código revisado. Toda alteração entra por pull request. |
| `producao` | O que está no Render (site `money-rank-web` e API `money-rank-api-django`). Sempre igual à `main`. |
| `claude/project-thread-0xpr6p` | Branch de trabalho do Claude. |
| `feat/landing-trajetoria-diario` | Guardada como arquivo: tem 3 commits da landing antiga que não estão na `main`. |

## Branches para apagar (em ordem de data)

| Branch | Último commit | Data | O que era | Situação |
| --- | --- | --- | --- | --- |
| `estrutura-base` | `8f73575` | 24/05/2026 | Fase 0: limpeza, contexto de login, rotas protegidas e tema MUI (versão Supabase). | Já na `main`. |
| `feature-auth-perfil` | `8f73575` | 24/05/2026 | Mesmo commit de `estrutura-base` (cadastro, perfil, painel do admin). | Já na `main`. |
| `feature-dashboard-ranking` | `aa4b96a` | 26/05/2026 | Painel interativo e ranking dinâmico. | Já na `main`. |
| `feature-trilha` | `60f5bd3` | 31/05/2026 | Trilha com abas de conteúdo e quiz com moedas. | Já na `main`. |
| `atualizacao-visual` | `ae975de` | 01/06/2026 | Navegação responsiva e refatoração visual. | Já na `main`. |
| `feature/capimentor-ia` | `7803d22` | 01/06/2026 | CapiMentor com Gemini. | Já na `main`. |
| `fix-gamificacao-backend` | `f74dab0` | 02/06/2026 | Correções de recompensa, mobile e Tailwind. | Já na `main`. |
| `feat/mvp-gamificacao-ia` | `6082c2d` | 04/08/2026 | MVP de gamificação; CapiMentor migrado para Firebase. Era o PR #1. | Já na `main`. |
| `feat/task-5-4-teacher-studio` | `12e81b4` | 04/08/2026 | Área do professor e Estúdio. | Já na `main`. |
| `chore/firebase-deploy-prep` | `d13b3cb` | 14/08/2026 | Preparação do deploy com Firebase e SQL Connect. O blueprint `money-rank-production` do Render seguia esta branch. | Já na `main`. |
| `new/fix-local-startup` | `4f0d998` | 13/09/2026 | Simplifica a inicialização local e remove o backend legado. Era o PR #2. | Já na `main`. |
| `new/redesign-sistemico` | `e6d7e44` | 14/09/2026 | Redesign do sistema e ajustes dos assistentes Gemini. | Já na `main`. |
| `deploy/money-rank-demo-render` | `a04b928` | 30/11/2026 | Publicação da demonstração no Render (`render.demo.yaml`, banco demo). O blueprint `Money Rank Demo` apontava para ela. | Já na `main`. |
| `feat/django-api` | `38a2961` | 11/12/2026 | Migração da API para Django, painéis da escola, visual pixelado e nova landing page. Era o PR #3. | Já na `main` (PR #6). |
| `feat/landing-trajetoria-diario` | `793ae29` | 01/12/2026 | Versão anterior da landing (trajetória, carrossel do CRIA, fotos do diário). | **3 commits não estão na `main`**: a landing foi refeita no PR #5. Esta branch fica. |
| `feat/oficina-ciencia-delas-redesign` | `793ae29` | 01/12/2026 | Mesmo commit da anterior. Era a branch publicada no Render até 11/12. | Mesmo commit da anterior: pode apagar. |

## Linha do tempo resumida

1. **Maio a junho de 2026:** primeira versão em React, Express e Supabase (cadastro, trilha, ranking, CapiMentor com Gemini).
2. **Agosto a setembro:** Firebase (login e CapiMentor), SQL Connect (Cloud SQL), área do professor e redesign.
3. **Outubro:** oficina Ciência Delas.
4. **30/11 a 11/12:** API em Python/Django, banco PostgreSQL, turmas e ranking por escola, visual pixelado e nova landing page.
5. **11/12:** `main` atualizada e fluxo `main` → `producao` → Render.
