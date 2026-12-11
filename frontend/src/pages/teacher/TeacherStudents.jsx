import { useMemo, useState } from 'react';
import { useTeacherWorkspace } from '../../contexts/TeacherWorkspaceContext';
import {
  PeriodSelectorBar,
  RefreshButton,
  TeacherError,
  TeacherLoading,
  TeacherPageHeader,
  formatDateTime,
  formatNumber,
} from '../../components/teacher/TeacherUi';

export default function TeacherStudents() {
  const { dashboard, isLoadingPeriods, isLoadingDashboard, errorMessage } = useTeacherWorkspace();
  const [classFilter, setClassFilter] = useState('ALL');
  const [searchTerm, setSearchTerm] = useState('');
  const [sortKey, setSortKey] = useState('totalPoints');

  const classNames = useMemo(() => [...new Set((dashboard?.students || []).map((student) => student.className).filter(Boolean))], [dashboard?.students]);

  const students = useMemo(() => {
    const search = searchTerm.trim().toLocaleLowerCase('pt-BR');
    return (dashboard?.students || [])
      .filter((student) => (classFilter === 'ALL' || student.className === classFilter)
        && (!search || student.preferredName.toLocaleLowerCase('pt-BR').includes(search)))
      .sort((left, right) => (sortKey === 'preferredName'
        ? left.preferredName.localeCompare(right.preferredName, 'pt-BR')
        : Number(right[sortKey] || 0) - Number(left[sortKey] || 0)));
  }, [classFilter, dashboard?.students, searchTerm, sortKey]);

  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Alunos"
        description="Acompanhamento individual das turmas regulares. Nomes são visíveis somente para professores; e-mail e identificadores não são exibidos."
        actions={<RefreshButton />}
      />
      <PeriodSelectorBar />
      <TeacherError message={errorMessage} />
      {(isLoadingPeriods || isLoadingDashboard) && <TeacherLoading />}

      {!isLoadingDashboard && dashboard && (
        <section className="mt-6 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6">
          <div className="grid gap-2 sm:grid-cols-3">
            <input type="search" value={searchTerm} onChange={(event) => setSearchTerm(event.target.value)} placeholder="Buscar aluno" aria-label="Buscar aluno" className="mr-field px-4 text-sm" />
            <select value={classFilter} onChange={(event) => setClassFilter(event.target.value)} aria-label="Filtrar turma" className="mr-field px-4 text-sm font-bold">
              <option value="ALL">Todas as turmas</option>
              {classNames.map((name) => <option key={name} value={name}>{name}</option>)}
            </select>
            <select value={sortKey} onChange={(event) => setSortKey(event.target.value)} aria-label="Ordenar" className="mr-field px-4 text-sm font-bold">
              <option value="totalPoints">Mais pontos</option>
              <option value="averageScore">Maior nota média</option>
              <option value="wrongAnswers">Mais erros</option>
              <option value="progressPercent">Mais progresso</option>
              <option value="preferredName">Nome (A–Z)</option>
            </select>
          </div>

          <div className="mt-5 overflow-x-auto">
            <table className="w-full min-w-[900px] border-collapse text-left text-sm">
              <thead>
                <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
                  <th className="px-3 py-3">Aluno</th>
                  <th className="px-3 py-3">Turma</th>
                  <th className="px-3 py-3">Progresso</th>
                  <th className="px-3 py-3">Tentativas</th>
                  <th className="px-3 py-3">Nota média</th>
                  <th className="px-3 py-3">Erros</th>
                  <th className="px-3 py-3">Saldo</th>
                  <th className="px-3 py-3">Pontos</th>
                  <th className="px-3 py-3">Atividade recente</th>
                </tr>
              </thead>
              <tbody>
                {students.map((student) => (
                  <tr key={student.key} className="border-b border-(--mr-border)/70 text-(--mr-text-soft) last:border-0">
                    <td className="px-3 py-4 font-bold text-(--mr-text)">{student.preferredName}</td>
                    <td className="px-3 py-4">{student.className}</td>
                    <td className="px-3 py-4"><span className="font-black">{student.progressPercent}%</span><span className="ml-2 text-xs text-(--mr-text-subtle)">Fase {student.currentPhase}</span></td>
                    <td className="px-3 py-4">{student.totalAttempts}</td>
                    <td className="px-3 py-4">{student.averageScore}%</td>
                    <td className="px-3 py-4">{student.wrongAnswers}</td>
                    <td className="px-3 py-4">{formatNumber(student.capiCoins)}</td>
                    <td className="px-3 py-4 font-black text-(--mr-accent-ink)">{formatNumber(student.totalPoints)}</td>
                    <td className="px-3 py-4 text-xs text-(--mr-text-subtle)">{formatDateTime(student.lastActivityAt)}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          {students.length === 0 && <p className="py-8 text-center text-sm text-(--mr-text-subtle)">Nenhum aluno corresponde aos filtros selecionados.</p>}
          <p className="mt-4 text-xs text-(--mr-text-subtle)">{students.length} aluno(s) exibido(s).</p>
        </section>
      )}
    </div>
  );
}
