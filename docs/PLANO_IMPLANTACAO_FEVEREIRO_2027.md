# Money Rank web: diagnóstico e plano até a implantação de fevereiro de 2027

Escrito em 11/12/2026. Implantação prevista: fevereiro de 2027, na ETE Jurandir Bezerra Lins, coletando dados dos alunos.

## Situação em 12/12/2026

O diagnóstico abaixo é de 11/12, antes da publicação. Desde então:

- **No ar:** a API Django (`money-rank-api-django`) e o site (`money-rank-web`) publicam da branch `producao`, que fica sempre igual à `main` (fluxo: branch de trabalho, PR para `main`, avançar `producao`, deploy manual no Render). A migração Django já está na `main`.
- **Login:** Firebase Auth com Google e App Check funcionando em produção.
- **Banco:** PostgreSQL grátis do Render (`money-rank-db-demo`), que **vence em 31/12/2026**. Precisa virar plano pago antes disso.
- **Etapa 1 (demonstração):** feita.
- **Etapa 3:** telas de turmas, temporadas e ranking por escola (PR #8); termo LGPD com registro do aceite, desligado até a escola validar (PR #9); revisão das telas no celular (PR #9); consentimento na exportação Excel e no Power BI (esta mudança). Detalhes em cada item abaixo.
- **Falta de você:** plano pago do banco e da API, exportar os dados antigos do Cloud SQL, lista de turmas da ETE, quem valida o termo, links da equipe na página inicial.

## 1. Diagnóstico

**A migração para Python já está feita no código.** Ela está na branch `feat/django-api` (último commit em 30/11/2026), não na `main`. A `main` ainda tem a versão antiga (React + Express + Supabase, de outubro).

| Peça | Estado em 11/12/2026 |
| --- | --- |
| API Django (`backend/django-api`) | Todas as 40 rotas que o site usa, com as mesmas respostas da API Node. 108 testes passam. Equivalência com a API Node conferida por scripts de comparação (fases 2 a 5 em `docs/MIGRACAO_DJANGO_POWER_BI.md`). |
| Login | Firebase Auth (Google) com App Check. Não é mais Supabase. |
| Banco | PostgreSQL. O de produção (Cloud SQL do SQL Connect) está **suspenso** desde o fim do teste grátis de 90 dias. |
| Site publicado | Visual novo no ar, mas as telas com dados não funcionam (o banco está suspenso e a API Node publicada é de 20/10). |
| API Django publicada | Ainda não existe no Render. |

Conferido nesta revisão (11/12/2026):

- Os 108 testes passam (Python 3.13).
- Num PostgreSQL 16 vazio: `migrate`, `seed_initial_data` duas vezes (140 itens, depois 0 novos), `makemigrations --check` sem mudanças, `scripts/smoke_postgres.py` ok, modelos iguais às 22 tabelas do banco.
- A imagem Docker da API foi construída e rodou como no Render (produção, banco novo, `MIGRATE_ON_START=true`): `/healthz` ok, `/readyz` com 140 itens, rota protegida responde 401. Isso estava na lista de "ainda não testado".
- Defeito encontrado e corrigido: o gunicorn 27 (instalado porque a versão não estava travada) tentava criar um socket de controle numa pasta sem permissão no contêiner e registrava um erro a cada início. Agora o `start.sh` usa `--no-control-socket` e a versão fica travada em `gunicorn>=27,<28`.

## 2. Teste de carga

`backend/django-api/scripts/load_test.py` simula uma turma entrando ao mesmo tempo: perfil, painel, período, ranking, trilha inicial, atividade da fase 1 (metade acerta, metade erra), progresso e extrato. São 12 requisições por aluno. Rodado com a imagem Docker, 40 alunos simultâneos, PostgreSQL local, limitando a CPU do contêiner:

| CPU do contêiner | Processos | Tempo da turma inteira | Envio da atividade (mediana) | Erros |
| --- | --- | --- | --- | --- |
| 0,1 (parecido com o plano grátis do Render) | 1 | 25,8 s | 4,1 s | 0 |
| 0,5 (parecido com o plano Starter) | 1 | 4,8 s | 0,8 s | 0 |
| 1,0 | 2 | 2,8 s | 0,4 s | 0 |

Conclusão: o plano grátis aguenta, mas com esperas de 4 a 6 segundos quando a turma toda clica junto, e ainda dorme depois de 15 minutos sem uso (a primeira chamada demora até 1 minuto). **Para fevereiro, use um plano pago sempre ligado** (o Render anuncia a partir de US$ 7/mês). O banco aqui era local, então no Render os tempos serão um pouco maiores; repetir o teste no ambiente real na etapa 4.

### Teste de capacidade (11/12/2026)

Mesmo roteiro de 12 requisições por aluno, todos começando juntos, subindo o tamanho do grupo até 400 alunos. API na imagem Docker com o código da `main`, PostgreSQL 16 local, CPU limitada no contêiner, 512 MB de memória.

| CPU (plano parecido) | Processos | 40 alunos | 100 alunos | 200 alunos | 400 alunos | Vazão | Erros |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0,1 (grátis) | 1 | 24 s | 59 s | 119 s | 260 s | ~20 req/s | 0 |
| 0,5 (Starter) | 1 | 3,6 s | 9,0 s | 19 s | 40 s | ~125 req/s | 0 |
| 1,0 (Standard) | 2 | 2,3 s | 5,2 s | 10 s | 19 s | ~240 req/s | 0 |

Tempo para enviar a atividade (mediana), a rota mais pesada:

| CPU | 40 | 100 | 200 | 400 |
| --- | --- | --- | --- | --- |
| 0,1 | 4,7 s | 10,5 s | 22 s | 48 s |
| 0,5 | 0,6 s | 1,6 s | 3,3 s | 6,8 s |
| 1,0 | 0,4 s | 0,9 s | 1,7 s | 3,3 s |

Leitura:
- Nenhum erro em nenhum cenário, nem com 400 alunos clicando no mesmo segundo. O sistema não cai: quando falta CPU, ele só fica mais lento.
- Memória: de 80 a 140 MB, bem abaixo dos 512 MB dos planos menores.
- Considerando espera de até ~2 s aceitável: plano grátis ≈ 15 alunos juntos; 0,5 CPU ≈ 100 a 120; 1 CPU ≈ 200 a 250. Na prática os alunos não clicam todos no mesmo segundo, então cada plano atende turmas maiores que esses números.
- O banco era local; no Render cada consulta ao banco leva alguns milissegundos a mais. Repetir contra o ambiente de demonstração antes do piloto.

## 3. O que esta branch (`claude/project-thread-0xpr6p`) adiciona

- Correção do gunicorn no contêiner (acima).
- CI: três jobs novos em `.github/workflows/quality.yml`: testes do Django e migrações em dia; PostgreSQL 16 com banco novo, carga inicial repetida, smoke e teste de carga com 20 alunos; construção da imagem Docker.
- `render.yaml`: e-mails de professor e admin saíram do Git (`sync: false`, valores só no painel).
- `render.demo.yaml`: blueprint completo do Plano A (API Django + PostgreSQL do Render, sem Cloud SQL), a partir da branch `deploy/money-rank-demo-render`.
- `scripts/load_test.py` e este plano.

## 4. Plano por etapas

### Etapa 0. Salvar os dados antigos (urgente, dezembro)
Só se os dados de 2026 importam (relatórios, FACEPE, pesquisa). O Cloud SQL suspenso tem cerca de 30 dias de carência antes de ser arquivado. Seguir o passo B1 de `docs/HANDOFF_CHATGPT_PUBLICACAO.md`. Se não importam, registrar a decisão e pular.

### Etapa 1. Demonstração no ar (dezembro)
Plano A com `render.demo.yaml` (passos A1 a A6 do handoff). Serve para a reunião com o diretor Marcelo e para testar o fluxo inteiro com contas reais.

### Etapa 2. Infraestrutura definitiva (até 15/01)
Decidir e montar (passos B2 a B4 do handoff):
- projeto Firebase: manter `money-rank` ou criar outro;
- banco definitivo: PostgreSQL pago do Render (mais simples, mesma região da API) ou Cloud SQL novo;
- API Django em plano pago sempre ligado, com backup diário do banco;
- domínio próprio, se houver.

### Etapa 3. Adaptar à ETE (até 31/01)
1. **Turmas e ranking por escola.** Feito na API em 11/12/2026: turmas cadastradas por escola, temporadas do ranking (semana, mês, trimestre ou livre) com prêmios, painel por aluno e acesso separado ao jogo. Detalhes em `docs/ESCOLAS_RANKING_E_JOGO.md`. Telas no frontend feitas em 11/12 (PR #8: `/professor/turmas`, ranking da escola em `/ranking`, `/admin/acessos`). Falta: a lista de turmas da ETE.
2. **LGPD e consentimento.** Os alunos são menores e os dados serão usados em pesquisa. Precisa de termo de consentimento dos responsáveis e assentimento do aluno, aceite registrado no sistema (data e versão do termo), política de privacidade e prazo de guarda. O texto deve ser validado com a escola. Feito em 11/12 (PR #9): rascunho do termo em `/consentimento`, aceite registrado com versão e data, revogação, e o painel do professor mostra quem aceitou. Fica desligado até a validação (`CONSENT_REQUIRED=true` liga). Ver `docs/LGPD_TERMO_RASCUNHO.md`. Falta: validar o texto, política de privacidade e prazo de guarda.
3. **Coleta de dados.** A exportação Excel do professor e as 9 views do Power BI (`backend/django-api/powerbi/`) já existem e escondem e-mails. Definir quais indicadores a pesquisa precisa e conferir se as views cobrem. Feito em 12/12: a aba Alunos da planilha ganhou a coluna `researchConsent` (sim/não) e o Power BI ganhou a view `analytics.dim_student_consent` (aceite vigente de cada aluno, sem o nome do responsável), para a pesquisa usar só quem autorizou. Agora são 13 views. Falta: a lista de indicadores da pesquisa.
4. **Revisão das telas** no celular e nos dois temas, e das fotos da equipe na página inicial. Celular feito em 11/12: todas as telas de aluno, professor e admin conferidas em 320px; só Oficinas transbordava, corrigido. Fotos da equipe atualizadas; faltam os links de LinkedIn, Instagram e Lattes.

### Etapa 4. Piloto (última semana de janeiro)
Uma turma ou um grupo de teste na ETE usando o ambiente definitivo. Repetir o teste de carga no Render (contra o ambiente de teste ou demonstração, nunca com dados reais). Corrigir o que aparecer.

### Etapa 5. Implantação (fevereiro)
Abrir para as turmas. Depois de alguns dias estável: desligar a API Node e o SQL Connect, fazer o merge de `feat/django-api` na `main` e atualizar a documentação.

## 5. Decisões que dependem de você

1. Os dados antigos do Cloud SQL precisam ser salvos?
2. Manter o projeto Firebase `money-rank` ou criar outro?
3. Banco definitivo: Render ou Cloud SQL? E o orçamento mensal (API e banco pagos)?
4. Quais turmas e séries da ETE vão participar?
5. Quem valida o termo de consentimento com a escola?
