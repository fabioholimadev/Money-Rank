import AutoGraph from '@mui/icons-material/AutoGraph';
import Download from '@mui/icons-material/Download';
import GroupsOutlined from '@mui/icons-material/GroupsOutlined';
import MonetizationOn from '@mui/icons-material/MonetizationOn';
import SchoolOutlined from '@mui/icons-material/SchoolOutlined';
import TaskAlt from '@mui/icons-material/TaskAlt';
import { Link } from 'react-router-dom';
import { useAuth } from '../../contexts/AuthContext';
import { useTeacherWorkspace } from '../../contexts/TeacherWorkspaceContext';
import {
  PeriodSelectorBar,
  ProgressBar,
  RefreshButton,
  SummaryCard,
  TeacherEmptyState,
  TeacherError,
  TeacherLoading,
  TeacherPageHeader,
  formatNumber,
} from '../../components/teacher/TeacherUi';

export default function TeacherOverview() {
  const { aluno } = useAuth();
  const {
    periods, dashboard, selectedPeriod, isLoadingPeriods, isLoadingDashboard, errorMessage, exportRegularCsv,
  } = useTeacherWorkspace();
  const summary = dashboard?.summary;

  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Visão geral"
        description={`Olá, ${aluno?.nome || 'professor'}${aluno?.school_name ? ` · ${aluno.school_name}` : ''}. Participação e progresso das turmas regulares no período selecionado.`}
        actions={(
          <>
            <button type="button" onClick={exportRegularCsv} disabled={!selectedPeriod || !dashboard || isLoadingDashboard} className="mr-button-secondary text-sm disabled:opacity-50">
              <Download sx={{ fontSize: 18 }} aria-hidden="true" /> Exportar planilha
            </button>
            <RefreshButton />
          </>
        )}
      />

      <PeriodSelectorBar />
      <TeacherError message={errorMessage} />
      {(isLoadingPeriods || isLoadingDashboard) && <TeacherLoading />}

      {!isLoadingPeriods && periods.length === 0 && !errorMessage && (
        <TeacherEmptyState
          title="Nenhum período cadastrado"
          message="Crie um período para delimitar os dados das turmas regulares. Oficinas têm períodos próprios e não aparecem aqui."
          action={<Link className="mr-button-primary" to="/professor/periodos">Criar período</Link>}
        />
      )}

      {!isLoadingDashboard && summary && (
        <>
          <section className="mt-6 grid gap-4 sm:grid-cols-2 xl:grid-cols-3">
            <SummaryCard Icon={GroupsOutlined} label="Alunos cadastrados" value={formatNumber(summary.totalStudents)} detail="Turmas regulares" />
            <SummaryCard Icon={AutoGraph} label="Participação" value={`${summary.participationRate}%`} detail={`${summary.participatingStudents} alunos no período`} accent="bg-emerald-500/10 text-emerald-300" />
            <SummaryCard Icon={MonetizationOn} label="Pontos competitivos" value={formatNumber(summary.totalPoints)} detail="Créditos válidos do período" accent="bg-(--mr-warning)/12 text-(--mr-warning-ink)" />
            <SummaryCard Icon={TaskAlt} label="Tentativas" value={formatNumber(summary.totalAttempts)} detail={`${summary.approvalRate}% aprovadas`} accent="bg-(--mr-info)/12 text-(--mr-info-ink)" />
            <SummaryCard Icon={SchoolOutlined} label="Média das notas" value={`${summary.averageScore}%`} detail="Tentativas deste período" />
            <SummaryCard Icon={TaskAlt} label="Trilha concluída" value={formatNumber(summary.completedTrailStudents)} detail="Progresso geral, não só do período" accent="bg-pink-500/10 text-pink-300" />
          </section>

          <section className="mt-8">
            <div className="mb-4">
              <p className="mr-eyebrow">Comparação coletiva</p>
              <h2 className="mt-1 text-2xl font-black">Turmas</h2>
            </div>
            <div className="grid gap-4 lg:grid-cols-2">
              {dashboard.classes.map((classMetric) => (
                <article key={classMetric.className} className="rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-6">
                  <div className="flex items-start justify-between gap-4">
                    <div>
                      <p className="text-xl font-black">{classMetric.className}</p>
                      <p className="mt-1 text-xs text-(--mr-text-subtle)">{classMetric.participatingStudents} de {classMetric.registeredStudents} participaram</p>
                    </div>
                    <div className="text-right">
                      <p className="text-2xl font-black text-(--mr-accent-ink)">{formatNumber(classMetric.totalPoints)}</p>
                      <p className="text-xs text-(--mr-text-subtle)">pontos</p>
                    </div>
                  </div>
                  <div className="mt-6 space-y-4">
                    <ProgressBar value={classMetric.participationRate} label="Participação no período" color="bg-emerald-500" />
                    <ProgressBar value={classMetric.progressPercent} label="Progresso geral da trilha" color="bg-(--mr-accent)" />
                  </div>
                  <div className="mt-5 grid grid-cols-2 gap-3 border-t border-(--mr-border) pt-5 text-sm">
                    <div><p className="text-(--mr-text-subtle)">Nota média</p><p className="mt-1 font-black">{classMetric.averageScore}%</p></div>
                    <div><p className="text-(--mr-text-subtle)">Tentativas</p><p className="mt-1 font-black">{formatNumber(classMetric.totalAttempts)}</p></div>
                  </div>
                </article>
              ))}
            </div>
          </section>

          <section className="mt-8 grid gap-3 sm:grid-cols-3">
            {[
              { to: '/professor/alunos', title: 'Ver alunos', text: 'Notas, erros e atividade recente de cada aluno.' },
              { to: '/professor/atividades', title: 'Ver dificuldades', text: 'Onde a turma mais erra em cada fase.' },
              { to: '/professor/oficinas', title: 'Oficinas', text: 'Crie oficinas com equipes e ranking próprios.' },
            ].map((item) => (
              <Link key={item.to} to={item.to} className="rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted) p-5 transition hover:border-(--mr-accent)">
                <p className="font-black text-(--mr-accent-ink)">{item.title} →</p>
                <p className="mt-1 text-sm text-(--mr-text-muted)">{item.text}</p>
              </Link>
            ))}
          </section>
        </>
      )}
    </div>
  );
}
