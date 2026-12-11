import CheckCircle from '@mui/icons-material/CheckCircle';
import Lock from '@mui/icons-material/Lock';
import MenuBook from '@mui/icons-material/MenuBook';
import PlayArrow from '@mui/icons-material/PlayArrow';
import { useLocation, useNavigate } from 'react-router-dom';

import { useAuth } from '../../contexts/AuthContext';
import { TRAIL_CATEGORIES } from '../../data/trailCategories';
import {
  getPhaseProgress,
  isActivityUnlocked,
  isPhaseCompleted,
  isPhaseUnlocked,
  normalizeCurrentPhase,
} from '../../lib/trailProgress';

function NavigationButton({
  active,
  disabled,
  icon,
  label,
  onClick,
}) {
  return (
    <button
      type="button"
      disabled={disabled}
      onClick={onClick}
      className={`flex min-h-9 w-full items-center gap-2 rounded-lg border px-2.5 py-2 text-left text-[0.7rem] font-bold transition-colors focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-(--mr-info) ${
        active
          ? 'border-(--mr-info)/50 bg-(--mr-accent)/15 text-(--mr-info-ink)'
          : disabled
            ? 'cursor-not-allowed border-(--mr-border)/70 bg-(--mr-canvas)/20 text-(--mr-border-strong)'
            : 'border-(--mr-border) bg-(--mr-canvas)/50 text-(--mr-text-muted) hover:border-(--mr-border-strong) hover:text-(--mr-text)'
      }`}
    >
      {icon}
      <span className="min-w-0 flex-1">{label}</span>
      {disabled && <Lock sx={{ fontSize: 13 }} aria-hidden="true" />}
    </button>
  );
}

function TrailNavigationList({
  modules,
  currentPhase,
  progressEntries,
  pathname,
  onNavigate,
}) {
  return (
    <ol className="space-y-3">
      {modules.map((module) => {
        const phaseProgress = getPhaseProgress(
          progressEntries,
          module.fase,
        );
        const phaseUnlocked =
          module.contentOnly ||
          isPhaseUnlocked(module.fase, currentPhase);
        const phaseCompleted = module.contentOnly
          ? currentPhase > 0
          : isPhaseCompleted(
              module.fase,
              currentPhase,
              phaseProgress,
            );
        const activityAllowed =
          !module.contentOnly &&
          isActivityUnlocked(
            module.fase,
            currentPhase,
            phaseProgress,
          );
        const contentPath = `${module.rota}/conteudo`;
        const activityPath = `${module.rota}/atividade`;

        return (
          <li
            key={module.id}
            className={`rounded-2xl border p-3 ${
              phaseUnlocked
                ? 'border-(--mr-border) bg-(--mr-surface-muted)/70'
                : 'border-(--mr-border-strong) bg-(--mr-canvas)/40 opacity-60'
            }`}
          >
            <div className="mb-2 flex items-center gap-2">
              <span
                className={`flex h-7 w-7 items-center justify-center rounded-lg bg-gradient-to-br text-xs font-black text-(--mr-text) ${module.cor}`}
              >
                {module.fase}
              </span>
              <div className="min-w-0 flex-1">
                <p className="text-[0.6rem] font-bold uppercase tracking-wider text-(--mr-text-subtle)">
                  {module.etapaLabel || `Fase ${module.fase}`}
                </p>
                <p className="truncate text-xs font-black text-(--mr-text)">
                  {module.titulo}
                </p>
              </div>
              {phaseCompleted && (
                <CheckCircle
                  sx={{ fontSize: 17 }}
                  className="text-emerald-400"
                  aria-label="Concluída"
                />
              )}
            </div>

            <div className="space-y-1.5">
              <NavigationButton
                active={pathname === contentPath}
                disabled={!phaseUnlocked}
                label={
                  module.contentOnly ? 'Introdução' : 'Conteúdo'
                }
                icon={<MenuBook sx={{ fontSize: 15 }} aria-hidden="true" />}
                onClick={() => onNavigate(contentPath)}
              />

              {!module.contentOnly && (
                <NavigationButton
                  active={pathname === activityPath}
                  disabled={!activityAllowed}
                  label={module.nomeAtividade}
                  icon={
                    <PlayArrow sx={{ fontSize: 15 }} aria-hidden="true" />
                  }
                  onClick={() => onNavigate(activityPath)}
                />
              )}
            </div>
          </li>
        );
      })}
    </ol>
  );
}

export default function TrailPhaseSidebar() {
  const navigate = useNavigate();
  const { pathname } = useLocation();
  const { aluno, trailProgress } = useAuth();
  const currentPhase = normalizeCurrentPhase(aluno?.fase_atual);
  const modules = TRAIL_CATEGORIES[0]?.modulos ?? [];
  const navigationProps = {
    modules,
    currentPhase,
    progressEntries: trailProgress,
    pathname,
    onNavigate: navigate,
  };

  return (
    <>
      <details className="rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted)/90 p-4 lg:hidden">
        <summary className="cursor-pointer text-sm font-black text-(--mr-text)">
          Navegação da trilha · Fase atual {currentPhase}
        </summary>
        <div className="mt-4">
          <TrailNavigationList {...navigationProps} />
        </div>
      </details>

      <aside className="sticky top-24 hidden max-h-[calc(100vh-7rem)] overflow-y-auto rounded-3xl border border-(--mr-border) bg-(--mr-canvas)/90 p-4 shadow-xl shadow-black/20 lg:block">
        <p className="mb-1 text-[0.65rem] font-black uppercase tracking-[0.2em] text-(--mr-info-ink)">
          Saúde &amp; Consumo
        </p>
        <h2 className="mb-4 text-base font-black text-(--mr-text)">
          Sua jornada
        </h2>
        <TrailNavigationList {...navigationProps} />
      </aside>
    </>
  );
}
