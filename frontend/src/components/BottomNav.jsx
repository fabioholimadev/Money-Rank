import { Link, useLocation } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import { getMobileShortcuts, isCurrentPath } from './navigationItems';

// Atalhos do celular. O menu completo (todas as abas e "Sair") fica no botão
// de menu do cabeçalho.
export default function BottomNav() {
  const { aluno } = useAuth();
  const { pathname } = useLocation();
  const items = getMobileShortcuts(aluno);
  if (!items.length) return null;

  return (
    <nav className="fixed inset-x-0 bottom-0 z-[55] block border-t-2 border-(--mr-border) bg-(--mr-canvas)/95 pb-[env(safe-area-inset-bottom)] backdrop-blur lg:hidden" aria-label="Atalhos">
      <div className="mx-auto flex h-[4.5rem] w-full max-w-lg items-center justify-around px-1 min-[390px]:px-2">
        {items.map((item) => {
          const active = isCurrentPath(pathname, item);
          const { Icon } = item;
          return (
            <Link
              key={item.to}
              to={item.to}
              aria-current={active ? 'page' : undefined}
              className={`flex min-w-0 flex-1 flex-col items-center gap-1 rounded-xl px-1 py-2 text-[0.62rem] font-black uppercase tracking-wide transition-colors min-[390px]:text-[0.68rem] ${active ? 'bg-(--mr-accent-soft) text-(--mr-accent-ink)' : 'text-(--mr-text-muted)'}`}
            >
              <Icon sx={{ fontSize: 25 }} aria-hidden="true" />
              {item.short}
            </Link>
          );
        })}
      </div>
    </nav>
  );
}
