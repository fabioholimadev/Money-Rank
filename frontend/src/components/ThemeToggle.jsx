import DarkModeRounded from '@mui/icons-material/DarkModeRounded';
import LightModeRounded from '@mui/icons-material/LightModeRounded';
import { useTheme } from '../contexts/ThemeContext';

export default function ThemeToggle({ className = '', showLabel = false }) {
  const { theme, toggleTheme } = useTheme();
  const isDark = theme === 'dark';
  const label = isDark ? 'Ativar modo claro' : 'Ativar modo escuro';

  return (
    <button
      type="button"
      onClick={toggleTheme}
      aria-label={label}
      title={label}
      className={`inline-flex min-h-11 items-center justify-center gap-2 whitespace-nowrap rounded-xl border-2 border-(--mr-border) bg-(--mr-surface) px-3 text-sm font-black text-(--mr-text-muted) transition-colors hover:border-(--mr-accent) hover:text-(--mr-accent-ink) ${className}`}
    >
      {isDark ? <LightModeRounded sx={{ fontSize: 20 }} aria-hidden="true" /> : <DarkModeRounded sx={{ fontSize: 20 }} aria-hidden="true" />}
      {showLabel && (isDark ? 'Modo claro' : 'Modo escuro')}
    </button>
  );
}
