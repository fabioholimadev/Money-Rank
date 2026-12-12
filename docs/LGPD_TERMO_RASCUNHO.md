# LGPD: termo de consentimento e registro do aceite (rascunho)

Escrito em 11/12/2026. **O texto é um rascunho** e precisa ser validado pela escola (direção da ETE Jurandir Bezerra Lins) e, se possível, por alguém da área jurídica antes de ser ligado. Não é parecer jurídico.

## Por que

Os alunos são menores de idade. A LGPD (art. 14) pede o consentimento específico de pelo menos um dos pais ou responsável para tratar dados de crianças e adolescentes no seu melhor interesse, e os dados também serão usados em pesquisa. Por isso o sistema registra:

- o **consentimento do responsável** (nome e parentesco);
- o **assentimento do aluno**;
- uma autorização **separada e opcional** para uso em pesquisa (dados sem nome e sem e-mail);
- a **versão do termo** e a **data** do aceite, e a data de revogação, se houver.

## Como funciona no sistema

| Peça | Onde |
| --- | --- |
| Texto mostrado ao aluno | `frontend/src/constants/consentTerm.js` |
| Tela | `/consentimento` (`frontend/src/pages/Consentimento.jsx`) |
| Bloqueio | `ConsentGate` antes das rotas da trilha regular. Só bloqueia se a API disser que o termo é obrigatório e ainda não foi aceito; em erro de rede, deixa passar. |
| API | `GET`/`POST /api/me/consent`, `POST /api/me/consent/revoke` (`core/views_consent.py`, `core/services/consent.py`) |
| Banco | tabela `consent_records` (migração `0003_consentimento_lgpd`) |
| Professor | `GET /api/schools/:id/students` devolve `consentAccepted` por aluno |
| Planilha do professor | aba Alunos com a coluna `researchConsent` (sim/não): só "sim" quando o aceite vigente autoriza a pesquisa |
| Power BI | view `analytics.dim_student_consent` (aceite mais recente não revogado, sem o nome do responsável). Para a pesquisa, filtrar `research_consent = TRUE` |

Variáveis da API (Render):

- `CONSENT_REQUIRED` (padrão `false`): com `true`, o aluno só entra na trilha depois de aceitar.
- `CONSENT_TERM_VERSION` (padrão `2027.1-rascunho`): ao mudar o texto do termo, mude a versão; quem aceitou a anterior precisará aceitar de novo.

**Para ligar:** validar o texto → ajustar `consentTerm.js` → definir `CONSENT_TERM_VERSION=2027.1` e `CONSENT_REQUIRED=true` no serviço da API → publicar.

Oficinas (participantes que entram por código de equipe) ainda não passam pelo termo. Se as oficinas forem abertas a menores fora da escola, avaliar um termo próprio.

## Pontos para a escola decidir

1. Quem é o **controlador** dos dados: a escola, o projeto Money Rank ou os dois (o texto hoje diz "o projeto, em parceria com a escola").
2. **Prazo de guarda**: o rascunho diz até 1 ano após o último acesso.
3. Se o aceite **na tela** basta ou se a escola quer também o termo **em papel** assinado (o sistema guarda o aceite digital de qualquer forma).
4. Contato oficial para pedidos de acesso, correção e exclusão (hoje: startup.moneyrank@gmail.com).
5. Se a pesquisa precisa de aprovação em comitê de ética; nesse caso o TCLE da pesquisa substitui o item opcional de pesquisa.

## Dados tratados (inventário)

| Dado | Origem | Uso |
| --- | --- | --- |
| Nome e e-mail da conta Google | Login (Firebase Auth) | Identificar a conta; o e-mail não aparece para colegas |
| Nome escolhido, turma, avatar | Perfil | Ranking e painel do professor |
| Respostas, moedas, fases, datas | Uso da trilha | Progresso, ranking, painel e (se autorizado) pesquisa sem identificação |
| Registro do aceite | Tela do termo | Prova do consentimento |

Não são coletados: senha, CPF, endereço, telefone, localização, fotos (exceto o avatar escolhido).
