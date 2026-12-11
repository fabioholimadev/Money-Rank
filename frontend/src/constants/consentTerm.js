// Texto do termo LGPD mostrado em /consentimento. RASCUNHO: precisa ser validado
// pela escola (e, se possível, por alguém da área jurídica) antes de ligar
// CONSENT_REQUIRED na API. Ao mudar o texto, mude também CONSENT_TERM_VERSION
// na API: quem aceitou a versão anterior terá de aceitar de novo.
// Fonte e explicações: docs/LGPD_TERMO_RASCUNHO.md

export const CONSENT_TERM = {
  title: 'Termo de consentimento e assentimento',
  intro: 'A Money Rank é uma plataforma de educação financeira e fiscal usada pela sua escola. Como você é menor de idade, precisamos da autorização do seu responsável e da sua concordância para guardar os dados abaixo. Leia com o seu responsável.',
  sections: [
    {
      title: 'Quem cuida dos dados',
      body: 'O projeto Money Rank, desenvolvido no Espaço CRIA da ETE Jurandir Bezerra Lins, em parceria com a escola. Contato: startup.moneyrank@gmail.com.',
    },
    {
      title: 'Quais dados guardamos',
      body: 'Nome e e-mail da conta Google usada para entrar, o nome que você escolheu, a turma, o avatar, as respostas das atividades, as moedas, as fases concluídas e as datas de acesso. Não guardamos senha, CPF, endereço, telefone nem localização.',
    },
    {
      title: 'Para que usamos',
      body: 'Para você usar a trilha, ganhar moedas e aparecer no ranking da escola; para o professor acompanhar o seu progresso; e, só se o responsável autorizar abaixo, para pesquisa sobre o aprendizado, sempre com os dados sem nome e sem e-mail.',
    },
    {
      title: 'Quem vê',
      body: 'Você, os professores da sua escola e a equipe do projeto. No ranking, os colegas da escola veem apenas o nome que você escolheu, a turma e os pontos. Não vendemos nem repassamos dados para outras empresas. Usamos serviços de hospedagem (Google Firebase para o login e Render para o sistema), que guardam os dados em nome do projeto.',
    },
    {
      title: 'Por quanto tempo',
      body: 'Enquanto você usar a plataforma e por até 1 ano depois do último acesso. Depois disso os dados são apagados ou ficam sem identificação.',
    },
    {
      title: 'Seus direitos',
      body: 'A qualquer momento, você ou o seu responsável podem pedir para ver, corrigir ou apagar os dados, ou retirar esta autorização, pelo e-mail acima ou pelo professor. Retirar a autorização não traz nenhum prejuízo na escola.',
    },
  ],
  guardianStatement: 'Sou responsável legal pelo(a) estudante e autorizo o uso dos dados descritos acima para as atividades da plataforma.',
  studentStatement: 'Li (ou leram para mim), entendi e concordo em usar a plataforma.',
  researchStatement: 'Autorizo também o uso dos dados, sem nome e sem e-mail, em pesquisa sobre o aprendizado (opcional).',
};
