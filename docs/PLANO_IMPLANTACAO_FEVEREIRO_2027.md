# Money Rank web: diagnóstico e plano até a implantação de fevereiro de 2027

Escrito em 11/12/2026. Implantação prevista: fevereiro de 2027, na ETE Jurandir Bezerra Lins, coletando dados dos alunos.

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
1. **Turmas da ETE.** Hoje as turmas são fixas no código: só `THIRD_DSA` e `THIRD_DSB` (3º DS A e B). Para a ETE, a turma precisa virar cadastro da escola (tabela de turmas ligada a `schools`), com migração do Django e ajuste nas telas de perfil, painel e exportação. Precisa da lista de turmas e séries que vão participar.
2. **LGPD e consentimento.** Os alunos são menores e os dados serão usados em pesquisa. Precisa de termo de consentimento dos responsáveis e assentimento do aluno, aceite registrado no sistema (data e versão do termo), política de privacidade e prazo de guarda. O texto deve ser validado com a escola.
3. **Coleta de dados.** A exportação Excel do professor e as 9 views do Power BI (`backend/django-api/powerbi/`) já existem e escondem e-mails. Definir quais indicadores a pesquisa precisa e conferir se as views cobrem.
4. **Revisão das telas** no celular e nos dois temas, e das fotos da equipe na página inicial.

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
