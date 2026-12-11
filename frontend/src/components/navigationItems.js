import AdminPanelSettingsRounded from '@mui/icons-material/AdminPanelSettingsRounded';
import AccountTreeRounded from '@mui/icons-material/AccountTreeRounded';
import AutoStoriesRounded from '@mui/icons-material/AutoStoriesRounded';
import BarChartRounded from '@mui/icons-material/BarChartRounded';
import CalendarMonthRounded from '@mui/icons-material/CalendarMonthRounded';
import Diversity3Rounded from '@mui/icons-material/Diversity3Rounded';
import EmojiEventsRounded from '@mui/icons-material/EmojiEventsRounded';
import VpnKeyRounded from '@mui/icons-material/VpnKeyRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import HomeRounded from '@mui/icons-material/HomeRounded';
import InsightsRounded from '@mui/icons-material/InsightsRounded';
import MapRounded from '@mui/icons-material/MapRounded';
import PersonRounded from '@mui/icons-material/PersonRounded';
import SchoolRounded from '@mui/icons-material/SchoolRounded';
import SettingsSuggestRounded from '@mui/icons-material/SettingsSuggestRounded';
import VisibilityRounded from '@mui/icons-material/VisibilityRounded';
import { getProfileRole, isProfileAdmin, USER_ROLES } from '../lib/roleAccess';

const STUDENT_SECTIONS = [
  {
    title: null,
    items: [
      { label: 'Início', short: 'Início', to: '/student', Icon: HomeRounded, exact: true },
      { label: 'Trilha', short: 'Trilha', to: '/trilha', Icon: MapRounded },
      { label: 'Ranking', short: 'Ranking', to: '/ranking', Icon: EmojiEventsRounded },
      { label: 'Perfil', short: 'Perfil', to: '/perfil', Icon: PersonRounded },
    ],
  },
];

const WORKSHOP_SECTIONS = [
  {
    title: null,
    items: [
      { label: 'Trilha da oficina', short: 'Oficina', to: '/trilha/oficina', Icon: MapRounded, exact: true },
      { label: 'Ranking', short: 'Ranking', to: '/ranking/oficina', Icon: EmojiEventsRounded },
      { label: 'Perfil', short: 'Perfil', to: '/perfil', Icon: PersonRounded },
    ],
  },
];

const TEACHER_SECTIONS = [
  {
    title: 'Acompanhamento',
    items: [
      { label: 'Visão geral', short: 'Geral', to: '/professor', Icon: InsightsRounded, exact: true },
      { label: 'Painel da escola', short: 'Escola', to: '/professor/escola', Icon: SchoolRounded },
      { label: 'Alunos', short: 'Alunos', to: '/professor/alunos', Icon: GroupsRounded },
      { label: 'Atividades', short: 'Atividades', to: '/professor/atividades', Icon: BarChartRounded },
    ],
  },
  {
    title: 'Gestão',
    items: [
      { label: 'Turmas e ranking', short: 'Turmas', to: '/professor/turmas', Icon: EmojiEventsRounded },
      { label: 'Oficinas', short: 'Oficinas', to: '/professor/oficinas', Icon: Diversity3Rounded },
      { label: 'Períodos', short: 'Períodos', to: '/professor/periodos', Icon: CalendarMonthRounded },
      { label: 'Estúdio de conteúdo', short: 'Estúdio', to: '/professor/estudio', Icon: AutoStoriesRounded },
    ],
  },
  {
    title: 'Ferramentas',
    items: [
      { label: 'Visão do aluno', short: 'Aluno', to: '/professor/visao-aluno', Icon: VisibilityRounded },
      { label: 'Sistema e testes', short: 'Sistema', to: '/professor/sistema', Icon: SettingsSuggestRounded },
    ],
  },
];

const ADMIN_SECTION = {
  title: 'Administração',
  items: [
    { label: 'Organização', short: 'Admin', to: '/admin', Icon: AccountTreeRounded, exact: true },
    { label: 'Escolas', short: 'Escolas', to: '/admin/escolas', Icon: SchoolRounded },
    { label: 'Professores', short: 'Professores', to: '/admin/professores', Icon: AdminPanelSettingsRounded },
    { label: 'Alunos', short: 'Alunos', to: '/admin/alunos', Icon: PersonRounded },
    { label: 'Oficinas', short: 'Oficinas', to: '/admin/oficinas', Icon: Diversity3Rounded },
    { label: 'Acessos', short: 'Acessos', to: '/admin/acessos', Icon: VpnKeyRounded },
  ],
};

export function getNavigationSections(profile) {
  const isTeacher = getProfileRole(profile) === USER_ROLES.TEACHER;
  const isAdmin = isProfileAdmin(profile);
  let sections;
  if (isTeacher) sections = TEACHER_SECTIONS;
  else if (isAdmin) sections = [];
  else sections = profile?.workshop ? WORKSHOP_SECTIONS : STUDENT_SECTIONS;
  return isAdmin ? [...sections, ADMIN_SECTION] : sections;
}

// Atalhos da barra inferior do celular: os quatro destinos mais usados.
export function getMobileShortcuts(profile) {
  const isTeacher = getProfileRole(profile) === USER_ROLES.TEACHER;
  const all = getNavigationSections(profile).flatMap((section) => section.items);
  if (isTeacher) {
    return ['/professor', '/professor/alunos', '/professor/oficinas', '/professor/atividades']
      .map((path) => all.find((item) => item.to === path)).filter(Boolean);
  }
  return all.slice(0, 4);
}

export function isCurrentPath(pathname, item) {
  if (item.exact) return pathname === item.to;
  return pathname === item.to || pathname.startsWith(`${item.to}/`);
}
