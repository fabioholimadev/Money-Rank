import { useMemo, useState } from 'react';
import { AdminFeedback, AdminPageHeader, SchoolSelect } from '../../components/admin/AdminUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';
import { setUserSchool } from '../../services/adminService';

const CLASS_LABELS = { THIRD_DSA: '3º DSA', THIRD_DSB: '3º DSB' };

export default function AdminStudents() {
  const { users, schools, run } = useAdminWorkspace();
  const [search, setSearch] = useState('');
  const [schoolFilter, setSchoolFilter] = useState('ALL');
  const [originFilter, setOriginFilter] = useState('ALL');

  const students = useMemo(() => {
    const term = search.trim().toLocaleLowerCase('pt-BR');
    return users
      .filter((user) => user.role !== 'TEACHER')
      .filter((user) => schoolFilter === 'ALL' || (schoolFilter === 'NONE' ? !user.schoolId : user.schoolId === schoolFilter))
      .filter((user) => originFilter === 'ALL' || (originFilter === 'WORKSHOP' ? Boolean(user.workshopEventId) : !user.workshopEventId))
      .filter((user) => !term || [user.preferredName, user.workshopName, user.workshopTeam].some((value) => String(value || '').toLocaleLowerCase('pt-BR').includes(term)));
  }, [originFilter, schoolFilter, search, users]);

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader title="Alunos" description="Todas as contas de estudante. Quem entra por uma oficina recebe automaticamente a escola dela; aqui você ajusta vínculos manualmente. E-mails de alunos não são exibidos." />
      <AdminFeedback />

      <section className="mt-6 grid gap-2 sm:grid-cols-3">
        <input type="search" value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Buscar aluno, oficina ou equipe" aria-label="Buscar aluno" className="mr-field px-4 text-sm" />
        <select value={schoolFilter} onChange={(event) => setSchoolFilter(event.target.value)} aria-label="Filtrar escola" className="mr-field px-3 text-sm font-bold">
          <option value="ALL">Todas as escolas</option>
          <option value="NONE">Sem escola</option>
          {schools.map((school) => <option key={school.id} value={school.id}>{school.name}</option>)}
        </select>
        <select value={originFilter} onChange={(event) => setOriginFilter(event.target.value)} aria-label="Filtrar origem" className="mr-field px-3 text-sm font-bold">
          <option value="ALL">Regular e oficina</option>
          <option value="REGULAR">Somente turmas regulares</option>
          <option value="WORKSHOP">Somente oficinas</option>
        </select>
      </section>

      <section className="mt-5 overflow-x-auto rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full min-w-[820px] border-collapse text-left text-sm">
          <thead>
            <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
              <th className="px-5 py-3">Aluno</th><th className="px-5 py-3">Origem</th><th className="px-5 py-3">CapiCoins</th><th className="px-5 py-3">Fase</th><th className="px-5 py-3">Escola</th>
            </tr>
          </thead>
          <tbody>
            {students.map((student) => (
              <tr key={student.uid} className="border-b border-(--mr-border)/70 last:border-0">
                <td className="px-5 py-3 font-bold">{student.preferredName}{student.isAdmin && <span className="ml-2 text-[10px] font-black uppercase text-(--mr-accent-ink)">admin</span>}</td>
                <td className="px-5 py-3 text-(--mr-text-muted)">
                  {student.workshopEventId
                    ? <>{student.workshopName}<span className="block text-xs text-(--mr-text-subtle)">{student.workshopTeam} · {student.workshopClassName}</span></>
                    : CLASS_LABELS[student.classGroup] || 'Turma regular'}
                </td>
                <td className="px-5 py-3">{student.capiCoins}</td>
                <td className="px-5 py-3">{student.currentPhase}</td>
                <td className="px-5 py-3">
                  <SchoolSelect aria-label={`Escola de ${student.preferredName}`} value={student.schoolId} onChange={(schoolId) => void run(() => setUserSchool(student.uid, schoolId), 'Escola do aluno atualizada.')} className="min-h-10" />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {students.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhum aluno corresponde aos filtros.</p>}
      </section>
      <p className="mt-3 text-xs text-(--mr-text-subtle)">{students.length} aluno(s) exibido(s).</p>
    </div>
  );
}
