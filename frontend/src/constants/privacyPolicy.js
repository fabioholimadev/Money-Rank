// Política de privacidade mostrada em /privacidade. RASCUNHO: precisa ser
// validada pela escola (e, se possível, por alguém da área jurídica). Usa as
// mesmas seções do termo de consentimento e acrescenta o que vale para todos
// os usuários (professores e visitantes também). Fonte: docs/LGPD_TERMO_RASCUNHO.md

import { CONSENT_TERM } from './consentTerm';

export const PRIVACY_POLICY = {
  title: 'Política de privacidade',
  updatedAt: 'dezembro de 2026',
  draft: true,
  intro: 'Esta página explica quais dados a plataforma Money Rank guarda, para que usa e quais são os seus direitos, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018). Os alunos menores de idade só usam a trilha depois que o responsável aceita o termo de consentimento.',
  sections: [
    ...CONSENT_TERM.sections,
    {
      title: 'Professores e administradores',
      body: 'Guardamos nome, e-mail da conta Google, escola e as ações feitas no painel (turmas, temporadas, oficinas e conteúdo), para que a escola saiba quem fez cada alteração.',
    },
    {
      title: 'Dados no seu navegador',
      body: 'O login do Google guarda uma sessão no navegador para você não precisar entrar toda vez. A plataforma também guarda preferências como o tema claro ou escuro. Não usamos cookies de publicidade nem ferramentas de rastreamento de terceiros.',
    },
    {
      title: 'Segurança',
      body: 'O acesso é feito só com conta Google, a conexão é criptografada (HTTPS) e cada pessoa vê apenas o que o papel dela permite: aluno, professor ou administrador. Planilhas e relatórios de pesquisa não trazem e-mail e identificam o aluno por um código.',
    },
    {
      title: 'Mudanças nesta política',
      body: 'Se mudarmos a forma de usar os dados, atualizamos esta página e o termo de consentimento ganha uma nova versão, que o responsável precisa aceitar de novo.',
    },
  ],
};
