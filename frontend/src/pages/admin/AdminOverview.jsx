import AccountTreeRounded from '@mui/icons-material/AccountTreeRounded';
import Diversity3Rounded from '@mui/icons-material/Diversity3Rounded';
import ExpandMoreRounded from '@mui/icons-material/ExpandMoreRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import MailOutlineRounded from '@mui/icons-material/MailOutlineRounded';
import PersonRounded from '@mui/icons-material/PersonRounded';
import SchoolRounded from '@mui/icons-material/SchoolRounded';
import { useMemo, useState } from 'react';
import { Link } from 'react-router-dom';
import { AdminFeedback, AdminPageHeader, CountPill } from '../../components/admin/AdminUi';
import { SummaryCard, TeacherLoading } from '../../components/teacher/TeacherUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';

function StudentList({ students }) {
  if (!students.length) return <p className="px-3 py-2 text-xs text-(--mr-text-subtle)">Nenhum aluno.</p>;
  return (
    <ul className="divide-y divide-(--mr-border)/70">
      {students.map((student) => (
        <li key={student.uid} className="flex flex-wrap items-center justify-between gap-2 px-3 py-2 text-sm">
          <span className="flex items-center gap-2 font-bold text-(--mr-text-soft)"><PersonRounded sx={{ fontSize: 16 }} className="text-(--mr-text-subtle)" />{student.preferredName}</span>
          <span className="text-xs text-(--mr-text-subtle)">
            {student.workshopName ? `${student.workshopName} · ${student.workshopTeam}` : 'Turma regular'}
            {' · '}{student.capiCoins} CapiCoins
          </span>
        </li>
      ))}
    </ul>
  );
}

function SchoolNode({ school, search }) {
  const [open, setOpen] = useState(false);
  const term = search.trim().toLocaleLowerCase('pt-BR');
  const matches = (text) => !term || String(text || '').toLocaleLowerCase('pt-BR').includes(term);
  const teachers = school.teachers.filter((teacher) => matches(school.name) || matches(teacher.preferredName) || matches(teacher.email)
    || teacher.dependents.some((student) => matches(student.preferredName)));
  const studentTotal = school.teachers.reduce((total, teacher) => total + teacher.dependents.length, 0) + school.unassignedStudents.length;
  if (term && !teachers.length && !matches(school.name) && !school.unassignedStudents.some((student) => matches(student.preferredName))) return null;
  const expanded = open || Boolean(term);

  return (
    <article className="rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
      <button type="button" onClick={() => setOpen((value) => !value)} aria-expanded={expanded} className="flex w-full items-center gap-4 p-5 text-left">
        <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-2xl bg-(--mr-accent-soft) text-(--mr-accent-ink)"><SchoolRounded /></span>
        <span className="min-w-0 flex-1">
          <span className="block truncate text-lg font-black text-(--mr-text)">{school.name}{!school.active && <span className="ml-2 text-xs text-(--mr-text-subtle)">(inativa)</span>}</span>
          <span className="block text-xs text-(--mr-text-subtle)">{[school.city, school.state].filter(Boolean).join(' / ') || 'Local não informado'}</span>
        </span>
        <span className="hidden gap-2 sm:flex">
          <CountPill>{school.teachers.length} prof.</CountPill>
          <CountPill>{studentTotal} alunos</CountPill>
          <CountPill>{school.workshopCount} oficinas</CountPill>
        </span>
        <ExpandMoreRounded className={`text-(--mr-text-subtle) transition-transform ${expanded ? 'rotate-180' : ''}`} />
      </button>
      {expanded && (
        <div className="space-y-3 border-t border-(--mr-border) p-5">
          {teachers.map((teacher) => (
            <details key={teacher.uid} className="rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted)" open={Boolean(term)}>
              <summary className="flex cursor-pointer list-none flex-wrap items-center gap-3 p-4">
                <GroupsRounded className="text-(--mr-accent-ink)" />
                <span className="font-black text-(--mr-text)">{teacher.preferredName}</span>
                <span className="text-xs text-(--mr-text-subtle)">{teacher.email}</span>
                {teacher.isAdmin && <span className="rounded-full bg-(--mr-accent-soft) px-2 py-0.5 text-[10px] font-black uppercase text-(--mr-accent-ink)">admin</span>}
                <span className="ml-auto flex gap-2"><CountPill>{teacher.dependents.length} dependentes</CountPill><CountPill>{teacher.workshops.length} oficinas</CountPill></span>
              </summary>
              <div className="border-t border-(--mr-border) p-2">
                {teacher.workshops.length > 0 && (
                  <p className="px-3 py-2 text-xs text-(--mr-text-muted)">
                    <Diversity3Rounded sx={{ fontSize: 15 }} className="mr-1 text-(--mr-text-subtle)" />
                    {teacher.workshops.map((workshop) => workshop.name).join(' · ')}
                  </p>
                )}
                <StudentList students={teacher.dependents.filter((student) => !term || matches(student.preferredName) || matches(teacher.preferredName) || matches(school.name))} />
              </div>
            </details>
          ))}
          {school.teachers.length === 0 && <p className="text-sm text-(--mr-text-muted)">Nenhum professor vinculado. <Link className="font-black text-(--mr-accent-ink)" to="/admin/professores">Adicionar professor</Link></p>}
          {school.pendingInvites.length > 0 && (
            <p className="flex items-center gap-2 text-xs text-(--mr-text-muted)"><MailOutlineRounded sx={{ fontSize: 16 }} /> Convites pendentes: {school.pendingInvites.map((invite) => invite.email).join(', ')}</p>
          )}
          {school.unassignedStudents.length > 0 && (
            <div className="rounded-2xl border border-dashed border-(--mr-border-strong)">
              <p className="px-4 pt-3 text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Alunos da escola sem professor responsável</p>
              <div className="p-2"><StudentList students={school.unassignedStudents.filter((student) => matches(student.preferredName) || matches(school.name))} /></div>
            </div>
          )}
        </div>
      )}
    </article>
  );
}

export default function AdminOverview() {
  const { tree, loading } = useAdminWorkspace();
  const [search, setSearch] = useState('');
  const totals = tree?.totals;
  const schools = useMemo(() => tree?.schools || [], [tree]);

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader
        title="Escolas, professores e alunos"
        description="Visão hierárquica da plataforma: cada escola, os professores que a representam e os alunos dependentes de cada professor (participantes das oficinas que ele criou)."
      />
      <AdminFeedback />
      {loading && !tree && <TeacherLoading />}

      {totals && (
        <section className="mt-6 grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          <SummaryCard Icon={SchoolRounded} label="Escolas" value={totals.schools} detail={`${totals.activeSchools} ativas`} />
          <SummaryCard Icon={GroupsRounded} label="Professores" value={totals.teachers} detail={`${totals.pendingInvites} convite(s) pendente(s)`} accent="bg-(--mr-info)/12 text-(--mr-info-ink)" />
          <SummaryCard Icon={PersonRounded} label="Alunos" value={totals.students} detail="Contas de estudante" accent="bg-emerald-500/10 text-emerald-300" />
          <SummaryCard Icon={Diversity3Rounded} label="Oficinas" value={totals.workshops} detail="Todas as escolas" accent="bg-pink-500/10 text-pink-300" />
        </section>
      )}

      {tree && (
        <>
          <div className="mt-8 flex flex-col gap-3 sm:flex-row sm:items-end sm:justify-between">
            <div>
              <p className="mr-eyebrow flex items-center gap-2"><AccountTreeRounded sx={{ fontSize: 16 }} /> Organização</p>
              <h2 className="mt-1 text-2xl font-black">Árvore da plataforma</h2>
            </div>
            <input type="search" value={search} onChange={(event) => setSearch(event.target.value)} placeholder="Buscar escola, professor ou aluno" aria-label="Buscar na árvore" className="mr-field px-4 text-sm sm:max-w-sm" />
          </div>
          <section className="mt-4 space-y-4">
            {schools.map((school) => <SchoolNode key={school.id} school={school} search={search} />)}
            {schools.length === 0 && (
              <div className="rounded-3xl border border-dashed border-(--mr-border-strong) p-8 text-center text-sm text-(--mr-text-muted)">
                Nenhuma escola cadastrada. <Link className="font-black text-(--mr-accent-ink)" to="/admin/escolas">Cadastrar a primeira escola</Link>
              </div>
            )}
          </section>

          {(tree.teachersWithoutSchool.length > 0 || tree.studentsWithoutSchool.length > 0) && (
            <section className="mt-8 grid gap-4 lg:grid-cols-2">
              <article className="rounded-3xl border border-(--mr-orange)/40 bg-(--mr-surface) p-5">
                <h3 className="font-black text-(--mr-orange-ink)">Professores sem escola ({tree.teachersWithoutSchool.length})</h3>
                <p className="mt-1 text-xs text-(--mr-text-muted)">Vincule-os em <Link className="font-black text-(--mr-accent-ink)" to="/admin/professores">Professores</Link>.</p>
                <ul className="mt-3 space-y-1 text-sm">{tree.teachersWithoutSchool.map((teacher) => <li key={teacher.uid} className="text-(--mr-text-soft)">{teacher.preferredName} <span className="text-xs text-(--mr-text-subtle)">{teacher.email}</span></li>)}</ul>
              </article>
              <article className="rounded-3xl border border-(--mr-orange)/40 bg-(--mr-surface) p-5">
                <h3 className="font-black text-(--mr-orange-ink)">Alunos sem escola ({tree.studentsWithoutSchool.length})</h3>
                <p className="mt-1 text-xs text-(--mr-text-muted)">Vincule-os em <Link className="font-black text-(--mr-accent-ink)" to="/admin/alunos">Alunos</Link>.</p>
              </article>
            </section>
          )}
        </>
      )}
    </div>
  );
}
