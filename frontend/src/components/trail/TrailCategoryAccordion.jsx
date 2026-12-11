import ExpandMore from '@mui/icons-material/ExpandMore';
import TrailModuleCard from './TrailModuleCard';
import {
  getPhaseProgress,
  isActivityUnlocked,
  isPhaseCompleted,
  isPhaseUnlocked,
} from '../../lib/trailProgress';

function calculateCategoryProgress(
  modules,
  currentPhase,
  progressEntries,
) {
  const interactiveModules = modules.filter(
    ({ contentOnly }) => !contentOnly,
  );

  if (interactiveModules.length === 0) {
    return {
      completedModules: 0,
      percentage: 0,
      totalModules: 0,
    };
  }

  const completedModules = interactiveModules.filter((module) =>
    isPhaseCompleted(
      module.fase,
      currentPhase,
      getPhaseProgress(progressEntries, module.fase),
    ),
  ).length;

  return {
    completedModules,
    totalModules: interactiveModules.length,
    percentage: Math.round(
      (completedModules / interactiveModules.length) * 100,
    ),
  };
}

export default function TrailCategoryAccordion({
  category,
  currentPhase,
  progressEntries,
  isOpen,
  onToggle,
  onNavigate,
}) {
  const Icone = category.Icone;
  const { completedModules, percentage, totalModules } =
    calculateCategoryProgress(
      category.modulos,
      currentPhase,
      progressEntries,
    );
  const contentId = `trail-category-${category.id}`;
  const triggerId = `${contentId}-trigger`;
  const categoryCompleted =
    completedModules === totalModules && totalModules > 0;

  return (
    <section
      className={`
        overflow-hidden rounded-3xl border border-(--mr-border) bg-(--mr-surface)
        shadow-2xl transition-all duration-300 hover:border-(--mr-accent)/50
      `}
    >
      <button
        id={triggerId}
        type="button"
        aria-controls={contentId}
        aria-expanded={isOpen}
        aria-label={`${isOpen ? 'Recolher' : 'Abrir'} ${category.titulo}`}
        onClick={onToggle}
        className="
          w-full px-5 py-5 text-left transition-colors hover:bg-(--mr-surface-muted)
          focus-visible:outline-2 focus-visible:outline-offset-[-4px]
          focus-visible:outline-(--mr-accent) sm:px-7 sm:py-6 cursor-pointer
        "
      >
        <span className="flex items-start gap-4">
          <span
            className={`
              flex h-14 w-14 flex-shrink-0 items-center justify-center
              rounded-2xl bg-gradient-to-br ${category.cor}
              shadow-lg shadow-black/30 border border-(--mr-border)
            `}
          >
            <Icone
              sx={{ fontSize: 28 }}
              className="text-(--mr-text)"
              aria-hidden="true"
            />
          </span>

          <span className="min-w-0 flex-1">
            <span className="text-[11px] font-black uppercase tracking-[0.25em] text-(--mr-accent-ink)">
              {category.etiqueta}
            </span>
            <span
              role="heading"
              aria-level="2"
              className="mt-1 block text-xl font-black tracking-tight text-(--mr-text) sm:text-2xl"
            >
              {category.titulo}
            </span>
            <span className="mt-2 block max-w-2xl text-xs leading-relaxed text-(--mr-text-muted) sm:text-sm">
              {category.descricao}
            </span>
          </span>

          <ExpandMore
            sx={{ fontSize: 28 }}
            aria-hidden="true"
            className={`
              mt-2 flex-shrink-0 text-(--mr-text-muted) transition-transform
              duration-300 ${isOpen ? 'rotate-180 text-(--mr-accent-ink)' : ''}
            `}
          />
        </span>

        <span className="mt-5 flex items-center gap-3">
          <span
            className="h-2.5 flex-1 overflow-hidden rounded-full bg-(--mr-surface-muted) border border-(--mr-border)"
            role="progressbar"
            aria-label={`Progresso em ${category.titulo}`}
            aria-valuemin="0"
            aria-valuemax="100"
            aria-valuenow={percentage}
          >
            <span
              className="block h-full rounded-full bg-(--mr-accent) transition-all duration-700 shadow-[0_0_8px_rgba(93,214,44,0.4)]"
              style={{ width: `${percentage}%` }}
            />
          </span>

          <span className="whitespace-nowrap text-xs font-black text-(--mr-accent-ink) tabular-nums">
            {categoryCompleted
              ? 'Concluída'
              : `${completedModules}/${totalModules} fases (${percentage}%)`}
          </span>
        </span>

        <span className="mt-3 block text-right text-[11px] font-black uppercase tracking-wider text-(--mr-text-subtle)">
          {isOpen ? 'Recolher fases' : 'Abrir fases'}
        </span>
      </button>

      {isOpen && (
        <div
          id={contentId}
          role="region"
          aria-labelledby={triggerId}
          className="border-t border-(--mr-border) bg-(--mr-canvas)/60 px-4 py-7 sm:px-8 sm:py-9"
        >
          <div className="relative mx-auto flex max-w-xl flex-col items-center">
            <div
              className="absolute bottom-8 left-1/2 top-8 z-0 w-0.5 -translate-x-1/2 bg-(--mr-border)"
              aria-hidden="true"
            />

            <div className="relative z-10 flex w-full flex-col items-center gap-6">
              {category.modulos.map((modulo, index) => {
                const phaseProgress = getPhaseProgress(
                  progressEntries,
                  modulo.fase,
                );
                const liberado = modulo.contentOnly
                  ? currentPhase >= 0
                  : isPhaseUnlocked(modulo.fase, currentPhase);
                const concluido = modulo.contentOnly
                  ? currentPhase > 0
                  : isPhaseCompleted(
                      modulo.fase,
                      currentPhase,
                      phaseProgress,
                    );

                return (
                  <TrailModuleCard
                    key={modulo.id}
                    modulo={modulo}
                    indice={index}
                    liberado={liberado}
                    concluido={concluido}
                    atividadeLiberada={isActivityUnlocked(
                      modulo.fase,
                      currentPhase,
                      phaseProgress,
                    )}
                    onNavigate={onNavigate}
                  />
                );
              })}
            </div>
          </div>
        </div>
      )}
    </section>
  );
}
