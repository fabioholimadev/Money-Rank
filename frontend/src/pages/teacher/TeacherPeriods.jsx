import { useTeacherWorkspace } from '../../contexts/TeacherWorkspaceContext';
import {
  PeriodSelectorBar,
  RefreshButton,
  StatusBadge,
  TeacherError,
  TeacherPageHeader,
  formatDate,
} from '../../components/teacher/TeacherUi';

export default function TeacherPeriods() {
  const { periods, selectedPeriodId, setSelectedPeriodId, errorMessage } = useTeacherWorkspace();

  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Períodos"
        description="Janelas de competição das turmas regulares. Só um período regular fica ativo por vez e eles não podem se sobrepor. Oficinas têm períodos próprios, criados na aba Oficinas."
        actions={<RefreshButton />}
      />
      <PeriodSelectorBar showManager />
      <TeacherError message={errorMessage} />

      <section className="mt-6 overflow-hidden rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full border-collapse text-left text-sm">
          <thead>
            <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
              <th className="px-5 py-3">Período</th>
              <th className="px-5 py-3">Início</th>
              <th className="px-5 py-3">Fim</th>
              <th className="px-5 py-3">Situação</th>
            </tr>
          </thead>
          <tbody>
            {periods.map((period) => (
              <tr
                key={period.id}
                onClick={() => setSelectedPeriodId(period.id)}
                className={`cursor-pointer border-b border-(--mr-border)/70 last:border-0 ${period.id === selectedPeriodId ? 'bg-(--mr-accent-soft)' : 'hover:bg-(--mr-surface-muted)'}`}
              >
                <td className="px-5 py-4 font-bold">{period.name}{period.recognizedByApi && <span className="ml-2 text-xs text-(--mr-accent-ink)">em vigor</span>}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{formatDate(period.startsAt)}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{formatDate(period.endsAt)}</td>
                <td className="px-5 py-4"><StatusBadge status={period.status} /></td>
              </tr>
            ))}
          </tbody>
        </table>
        {periods.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhum período criado. Use “Gerenciar períodos” acima.</p>}
      </section>
    </div>
  );
}
