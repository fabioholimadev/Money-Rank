# 🏆 Money Rank

> Formando a próxima geração de jovens financeiramente livres.

**Plataforma educacional gamificada de educação financeira e fiscal para escolas.** 2º lugar no Ciência Jovem 2026 (ensino médio técnico), desenvolvida no Espaço CRIA da ETE Jurandir Bezerra Lins (Igarassu-PE).

🌐 **No ar:** [money-rank-frontend.onrender.com](https://money-rank-frontend.onrender.com) · 🎲 **Jogo físico-digital:** [money-rank-jogo](https://github.com/fabioholimadev/money-rank-jogo) (privado)

> Para retomar o desenvolvimento, comece por [`docs/CONTEXTO_GERAL_PROJETO.md`](docs/CONTEXTO_GERAL_PROJETO.md).
> O índice técnico, o histórico e o planejamento ficam em [`docs/README.md`](docs/README.md).
> Implantação na escola: [`docs/PLANO_IMPLANTACAO_FEVEREIRO_2027.md`](docs/PLANO_IMPLANTACAO_FEVEREIRO_2027.md).

O **Money Rank** ensina educação financeira e fiscal para a Geração Z de forma prática e visual: como os impostos sobre o consumo (ICMS, IBS, CBS) impactam o dia a dia e financiam serviços essenciais como o SUS e a educação. A plataforma apoia o professor na aplicação do jogo, organiza turmas e temporadas e coleta dados de aprendizagem.

## 🎯 O Problema que Resolvemos
* **46,7%** dos jovens de 15 anos no Brasil estão no nível mais básico de letramento financeiro mundial (PISA 2022).
* **74%** dos brasileiros não sabem o quanto pagam de impostos embutidos nas compras diárias.
* **90%** dos estudantes desconhecem o conceito de sonegação fiscal e o impacto disso nos serviços públicos.

## ✨ Funcionalidades (Features)
* **Trilhas Pedagógicas:** Aprenda sobre tributos e controle de gastos em missões curtas e interativas.
* **Sistema de Recompensas:** Ganhe moedas (XP) ao desvendar impostos ocultos em cupons fiscais.
* **Impacto Social Visível:** Mecânica que mostra o dinheiro dos impostos virtuais sendo convertido em infraestrutura de saúde e educação.
* **Autenticação Segura:** Acesso exclusivo com conta Google pelo Firebase Auth.

## 🚀 Tecnologias

| Camada | Tecnologia |
| --- | --- |
| Front-end | React (Vite), Tailwind CSS, React Router DOM |
| API | Python e Django (`backend/django-api`), servida com Gunicorn no Render |
| Banco de dados | PostgreSQL |
| Login e proteção | Firebase Authentication (Google) e Firebase App Check |
| Dados e pesquisa | Planilha do professor e modelo para Power BI |

A API Node antiga (`backend/render-api`) e as Cloud Functions ficam só como referência. A configuração antiga do Firebase foi para [`docs/legado/README_FIREBASE.md`](docs/legado/README_FIREBASE.md).

## ▶️ Como rodar

- Guia completo: [`docs/COMO_RODAR_LOCALMENTE.md`](docs/COMO_RODAR_LOCALMENTE.md).
- API Django: [`backend/django-api/README.md`](backend/django-api/README.md).
- Front-end: `cd frontend && npm ci && npm run dev` (abre em `http://localhost:5173`).

## 👥 Papéis na plataforma

Administrador, escolas, professores e alunos. As trilhas são fixas e editadas pelo administrador; o ranking é por escola, em temporadas definidas pela própria escola; as oficinas têm competição própria, fora do ranking.

## 🧠 Atividades do Épico 3

A documentação pedagógica e técnica das atividades fica em `docs/epic-3`.
O estudo de caso **O Custo do Vício** possui três personagens, cinco decisões
sem alternativa errada e repetição competitiva registrada pelo SQL Connect.
Consulte [`docs/epic-3/custo-vicio-estudo-caso.md`](docs/epic-3/custo-vicio-estudo-caso.md).

**A Ilusão do Dinheiro** usa seis decisões ramificadas, caixa narrativo e
quatro finais sem misturar valores simulados com a carteira competitiva.
Consulte [`docs/epic-3/ilusao-dinheiro-caminhos.md`](docs/epic-3/ilusao-dinheiro-caminhos.md).

**A Engenharia do Desejo** sorteia publicidades documentadas e peças
inventadas, revela evidências somente depois da resposta e mantém as fontes em
um banco auditável. Consulte
[`docs/epic-3/engenharia-desejo-fato-fake.md`](docs/epic-3/engenharia-desejo-fato-fake.md).

## Sobre o projeto e o jogo

O Money Rank reúne iniciativas de educação financeira e fiscal. Este repositório apresenta a plataforma; o [Money Rank Jogo](https://github.com/fabioholimadev/money-rank-jogo) é a frente do jogo físico-digital, desenvolvida no Espaço CRIA da ETE Jurandir Bezerra Lins.

## Fluxo de branches

- `main`: código revisado e aprovado. Toda alteração entra por pull request.
- `producao`: o que está publicado no Render. Fica sempre igual à `main`.
- Branches de trabalho (`feat/...`, `fix/...`, `claude/...`): saem da `main` e voltam para ela por pull request.

O histórico das branches antigas está em [`docs/HISTORICO_BRANCHES.md`](docs/HISTORICO_BRANCHES.md).

Para publicar: mescle o PR na `main`, depois abra um PR de `main` para `producao` (ou avance `producao` até a `main`) e dispare o deploy no Render.
