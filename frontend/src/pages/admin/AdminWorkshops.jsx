import { useMemo, useState } from 'react';
import { AdminFeedback, AdminPageHeader } from '../../components/admin/AdminUi';
import { StatusBadge, formatDate } from '../../components/teacher/TeacherUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';

export default function AdminWorkshops() {
  const { workshops, schools, schoolsById } = useAdminWorkspace();
  const [schoolFilter, setSchoolFilter] = useState('ALL');
  const visible = useMemo(() => workshops.filter((workshop) => schoolFilter === 'ALL'
    || (schoolFilter === 'NONE' ? !workshop.schoolId : workshop.schoolId === schoolFilter)), [schoolFilter, workshops]);

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader title="Oficinas" description="Todas as oficinas da plataforma. A escola é herdada do professor que criou a oficina." />
      <AdminFeedback />
      <select value={schoolFilter} onChange={(event) => setSchoolFilter(event.target.value)} aria-label="Filtrar escola" className="mr-field mt-6 max-w-sm px-3 text-sm font-bold">
        <option value="ALL">Todas as escolas</option>
        <option value="NONE">Sem escola</option>
        {schools.map((school) => <option key={school.id} value={school.id}>{school.name}</option>)}
      </select>
      <section className="mt-5 overflow-x-auto rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full min-w-[820px] border-collapse text-left text-sm">
          <thead>
            <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
              <th className="px-5 py-3">Oficina</th><th className="px-5 py-3">Escola</th><th className="px-5 py-3">Professor</th><th className="px-5 py-3">Janela</th><th className="px-5 py-3">Equipes</th><th className="px-5 py-3">Participantes</th><th className="px-5 py-3">Situação</th>
            </tr>
          </thead>
          <tbody>
            {visible.map((workshop) => (
              <tr key={workshop.id} className="border-b border-(--mr-border)/70 last:border-0">
                <td className="px-5 py-4 font-bold">{workshop.name}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{schoolsById.get(workshop.schoolId)?.name || '—'}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{workshop.createdByName || '—'}</td>
                <td className="px-5 py-4 text-xs text-(--mr-text-subtle)">{formatDate(workshop.startsAt)}<br />{formatDate(workshop.endsAt)}</td>
                <td className="px-5 py-4">{workshop.teamCount}</td>
                <td className="px-5 py-4">{workshop.participantCount}</td>
                <td className="px-5 py-4"><StatusBadge status={workshop.periodStatus} /></td>
              </tr>
            ))}
          </tbody>
        </table>
        {visible.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhuma oficina.</p>}
      </section>
    </div>
  );
}
