import CloseRounded from '@mui/icons-material/CloseRounded';
import LocalFireDepartmentRounded from '@mui/icons-material/LocalFireDepartmentRounded';
import LogoutRounded from '@mui/icons-material/LogoutRounded';
import MenuOpenRounded from '@mui/icons-material/MenuOpenRounded';
import MenuRounded from '@mui/icons-material/MenuRounded';
import MonetizationOnRounded from '@mui/icons-material/MonetizationOnRounded';
import StarRounded from '@mui/icons-material/StarRounded';
import { useEffect, useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { getHomePathForProfile, getProfileRole, isProfileAdmin, USER_ROLES } from '../lib/roleAccess';
import { BrandMark, BrandWordmark } from './BrandIdentity';
import ThemeToggle from './ThemeToggle';
import { getNavigationSections, isCurrentPath } from './navigationItems';

function formatCompact(value) {
  const number = Number(value) || 0;
  if (number < 1000) return String(number);
  return `${(number / 1000).toFixed(number >= 10000 ? 0 : 1)}k`;
}

function roleLabel(profile) {
  const isTeacher = getProfileRole(profile) === USER_ROLES.TEACHER;
  if (isTeacher && isProfileAdmin(profile)) return 'Professor · Admin';
  if (isTeacher) return 'Professor';
  if (isProfileAdmin(profile)) return 'Administrador';
  return profile?.turma || 'Estudante';
}

function NavigationList({ sections, collapsed, pathname, onNavigate }) {
  return (
    <nav className="flex flex-col gap-5" aria-label="Navegação principal">
      {sections.map((section, index) => (
        <div key={section.title || index}>
          {section.title && !collapsed && (
            <p className="mb-2 px-4 text-[0.68rem] font-black uppercase tracking-[0.18em] text-(--mr-text-subtle)">{section.title}</p>
          )}
          {section.title && collapsed && index > 0 && <hr className="mx-3 mb-3 border-(--mr-border)" />}
          <div className="flex flex-col gap-1">
            {section.items.map((item) => {
              const active = isCurrentPath(pathname, item);
              const { Icon } = item;
              return (
                <Link
                  key={item.to}
                  to={item.to}
                  onClick={onNavigate}
                  aria-current={active ? 'page' : undefined}
                  title={collapsed ? item.label : undefined}
                  className={`flex min-h-12 items-center rounded-xl border-2 text-sm font-extrabold transition-colors ${collapsed ? 'justify-center px-2' : 'gap-3 px-4'} ${
                    active
                      ? 'border-(--mr-accent)/60 bg-(--mr-accent-soft) text-(--mr-accent-ink)'
                      : 'border-transparent text-(--mr-text-soft) hover:bg-(--mr-surface-muted) hover:text-(--mr-text)'
                  }`}
                >
                  <Icon sx={{ fontSize: 23 }} aria-hidden="true" />
                  {!collapsed && item.label}
                </Link>
              );
            })}
          </div>
        </div>
      ))}
    </nav>
  );
}

export default function TopBar({ collapsed = false, onToggle }) {
  const { aluno, logout } = useAuth();
  const { pathname } = useLocation();
  const navigate = useNavigate();
  const [mobileOpen, setMobileOpen] = useState(false);

  useEffect(() => {
    if (!mobileOpen) return undefined;
    const onKey = (event) => { if (event.key === 'Escape') setMobileOpen(false); };
    window.addEventListener('keydown', onKey);
    return () => window.removeEventListener('keydown', onKey);
  }, [mobileOpen]);

  if (!aluno) return null;

  const isTeacher = getProfileRole(aluno) === USER_ROLES.TEACHER;
  const isStudentView = !isTeacher && !isProfileAdmin(aluno);
  const sections = getNavigationSections(aluno);
  const homePath = getHomePathForProfile(aluno);

  const handleLogout = async () => {
    try {
      await logout();
      navigate('/login', { replace: true });
    } catch (error) {
      console.error('Não foi possível encerrar a sessão:', error);
    }
  };

  const accountCard = (
    <div className="rounded-2xl border-2 border-(--mr-border) bg-(--mr-surface-muted) p-3">
      <p className="truncate text-sm font-black text-(--mr-text)">{aluno.nome_preferido || aluno.nome || 'Money Rank'}</p>
      <p className="mt-0.5 truncate text-xs font-bold text-(--mr-text-muted)">{roleLabel(aluno)}{aluno.school_name ? ` · ${aluno.school_name}` : ''}</p>
    </div>
  );

  return (
    <>
      <header className="fixed inset-x-0 top-0 z-40 flex h-16 items-center justify-between gap-3 border-b-2 border-(--mr-border) bg-(--mr-canvas)/95 px-3 backdrop-blur sm:px-5 lg:hidden">
        <Link aria-label="Money Rank — ir para o início" className="flex items-center gap-2 rounded-xl" to={homePath}>
          <BrandMark alt="" className="h-10 w-10" />
          <BrandWordmark className="h-8" alt="Money Rank" />
        </Link>
        <div className="flex items-center gap-2">
          <ThemeToggle />
          <button type="button" onClick={() => setMobileOpen(true)} aria-label="Abrir menu" aria-expanded={mobileOpen} className="inline-flex min-h-11 min-w-11 items-center justify-center rounded-xl border-2 border-(--mr-border) bg-(--mr-surface) text-(--mr-text)">
            <MenuRounded />
          </button>
        </div>
      </header>

      {mobileOpen && (
        <div className="fixed inset-0 z-[70] lg:hidden" role="dialog" aria-modal="true" aria-label="Menu">
          <button type="button" aria-label="Fechar menu" className="absolute inset-0 bg-black/50" onClick={() => setMobileOpen(false)} />
          <aside className="absolute inset-y-0 right-0 flex w-[min(20rem,88vw)] flex-col gap-5 overflow-y-auto border-l-2 border-(--mr-border) bg-(--mr-canvas) p-5">
            <div className="flex items-center justify-between">
              <BrandWordmark className="h-9" />
              <button type="button" onClick={() => setMobileOpen(false)} aria-label="Fechar menu" className="inline-flex min-h-11 min-w-11 items-center justify-center rounded-xl text-(--mr-text-muted)"><CloseRounded /></button>
            </div>
            {accountCard}
            <NavigationList sections={sections} collapsed={false} pathname={pathname} onNavigate={() => setMobileOpen(false)} />
            <button type="button" onClick={handleLogout} className="mt-auto flex min-h-12 items-center gap-3 rounded-xl px-4 font-black text-(--mr-text-muted) hover:bg-(--mr-surface-muted) hover:text-(--mr-danger-ink)">
              <LogoutRounded aria-hidden="true" /> Sair
            </button>
          </aside>
        </div>
      )}

      <aside className={`fixed inset-y-0 left-0 z-40 hidden flex-col overflow-y-auto border-r-2 border-(--mr-border) bg-(--mr-canvas) py-6 transition-[width,padding] duration-300 lg:flex ${collapsed ? 'w-[5.75rem] px-3' : 'w-[17.5rem] px-4'}`}>
        <div className={`flex items-center ${collapsed ? 'justify-center' : 'gap-3 px-1'}`}>
          <button
            type="button"
            onClick={onToggle}
            className="group relative flex h-12 w-12 shrink-0 items-center justify-center rounded-full"
            aria-label={collapsed ? 'Abrir barra lateral' : 'Recolher barra lateral'}
            aria-expanded={!collapsed}
            title={collapsed ? 'Abrir menu' : 'Recolher menu'}
          >
            <BrandMark className="h-12 w-12" alt="" />
            <MenuOpenRounded className={`absolute -bottom-1.5 -right-1.5 rounded-full border-2 border-(--mr-canvas) bg-(--mr-accent) p-0.5 text-(--mr-on-accent) transition-transform ${collapsed ? 'rotate-180' : ''}`} sx={{ fontSize: 18 }} />
          </button>
          {!collapsed && (
            <Link to={homePath} className="min-w-0 rounded-lg" aria-label="Money Rank — ir para o início">
              <BrandWordmark className="h-10" alt="" />
            </Link>
          )}
        </div>

        <div className="mt-8">
          <NavigationList sections={sections} collapsed={collapsed} pathname={pathname} />
        </div>

        <div className="mt-auto space-y-3 pt-6">
          {isStudentView && !collapsed && (
            <div className="grid grid-cols-3 gap-2" aria-label="Resumo do progresso">
              <span className="flex min-h-11 items-center justify-center gap-1 rounded-xl border-2 border-(--mr-border) bg-(--mr-surface-muted) font-black text-(--mr-orange-ink)" title="Sequência">
                <LocalFireDepartmentRounded sx={{ fontSize: 20 }} /> {formatCompact(aluno.streak_atual)}
              </span>
              <span className="flex min-h-11 items-center justify-center gap-1 rounded-xl border-2 border-(--mr-border) bg-(--mr-surface-muted) font-black text-(--mr-accent-ink)" title="CapiCoins">
                <MonetizationOnRounded sx={{ fontSize: 20 }} /> {formatCompact(aluno.capicoins)}
              </span>
              <span className="flex min-h-11 items-center justify-center gap-1 rounded-xl border-2 border-(--mr-border) bg-(--mr-surface-muted) font-black text-(--mr-info-ink)" title="Fase">
                <StarRounded sx={{ fontSize: 19 }} /> {aluno.fase_atual ?? 0}
              </span>
            </div>
          )}
          {!collapsed && accountCard}
          <div className={`flex gap-2 ${collapsed ? 'flex-col items-center' : ''}`}>
            <ThemeToggle className={collapsed ? '' : 'flex-1'} showLabel={!collapsed} />
            <button type="button" onClick={handleLogout} title="Sair" className={`flex min-h-11 items-center justify-center rounded-xl border-2 border-transparent font-black text-(--mr-text-muted) transition-colors hover:bg-(--mr-surface-muted) hover:text-(--mr-danger-ink) ${collapsed ? 'w-11' : 'gap-2 px-3'}`}>
              <LogoutRounded aria-hidden="true" /> {!collapsed && 'Sair'}
            </button>
          </div>
        </div>
      </aside>
    </>
  );
}
