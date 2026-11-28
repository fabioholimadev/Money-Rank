import { useTeacherWorkspace } from '../../contexts/TeacherWorkspaceContext';
import {
  PeriodSelectorBar,
  ProgressBar,
  RefreshButton,
  TeacherError,
  TeacherLoading,
  TeacherPageHeader,
} from '../../components/teacher/TeacherUi';

function difficultyColor(rate) {
  if (rate >= 50) return 'bg-(--mr-danger)';
  if (rate >= 30) return 'bg-(--mr-orange)';
  return 'bg-emerald-500';
}

export default function TeacherActivities() {
  const { dashboard, isLoadingPeriods, isLoadingDashboard, errorMessage } = useTeacherWorkspace();
  const phases = [...(dashboard?.phases || [])].sort((left, right) => right.difficultyRate - left.difficultyRate);

  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Atividades"
        description="Onde a turma encontra dificuldade. A dificuldade é a proporção de respostas erradas entre todas as respostas do período; as fases aparecem da mais difícil para a mais fácil."
        actions={<RefreshButton />}
      />
      <PeriodSelectorBar />
      <TeacherError message={errorMessage} />
      {(isLoadingPeriods || isLoadingDashboard) && <TeacherLoading />}

      {!isLoadingDashboard && dashboard && (
        <section className="mt-6 space-y-4">
          {phases.map((phase) => (
            <article key={phase.phaseNumber} className="grid gap-4 rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-5 lg:grid-cols-[minmax(220px,1fr)_minmax(260px,1.4fr)_auto] lg:items-center">
              <div>
                <p className="text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Fase {phase.phaseNumber}</p>
                <h3 className="mt-1 font-black">{phase.title}</h3>
                <p className="mt-1 text-xs text-(--mr-text-subtle)">{phase.studentsCompleted} concluíram · {phase.totalAttempts} tentativas</p>
              </div>
              <ProgressBar value={phase.difficultyRate} label="Dificuldade observada" color={difficultyColor(phase.difficultyRate)} />
              <div className="flex gap-6 text-sm lg:text-right">
                <div><p className="text-(--mr-text-subtle)">Média</p><p className="font-black">{phase.averageScore}%</p></div>
                <div><p className="text-(--mr-text-subtle)">Aprovação</p><p className="font-black">{phase.approvalRate}%</p></div>
              </div>
            </article>
          ))}
          {phases.length === 0 && <p className="rounded-2xl border border-dashed border-(--mr-border-strong) p-8 text-center text-sm text-(--mr-text-muted)">Ainda não há tentativas registradas neste período.</p>}
        </section>
      )}
    </div>
  );
}
