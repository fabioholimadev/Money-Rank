import PersonAddRounded from '@mui/icons-material/PersonAddRounded';
import { useMemo, useState } from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { AdminFeedback, AdminPageHeader, SchoolSelect } from '../../components/admin/AdminUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';
import { assignTeacher, deleteInvite, revokeTeacher, setUserSchool } from '../../services/adminService';

export default function AdminTeachers() {
  const { aluno } = useAuth();
  const { users, invites, schools, schoolsById, run } = useAdminWorkspace();
  const [email, setEmail] = useState('');
  const [schoolId, setSchoolId] = useState('');
  const [busy, setBusy] = useState(false);
  const [pendingRevoke, setPendingRevoke] = useState(null);

  const teachers = useMemo(() => users.filter((user) => user.role === 'TEACHER'), [users]);
  const pendingInvites = invites.filter((invite) => !invite.acceptedAt);

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    const result = await run(
      () => assignTeacher({ email, schoolId }),
      (response) => (response?.status === 'PROMOTED'
        ? `${response.promoted?.preferredName || email} agora é professor(a) da escola.`
        : `Convite registrado. ${email} vira professor(a) ao entrar e completar o perfil.`),
    );
    setBusy(false);
    if (result) setEmail('');
  }

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader title="Professores" description="Professores representam a escola. Informe o e-mail Google da pessoa: quem já tem conta é promovido na hora; quem ainda não entrou recebe o papel no primeiro acesso." />
      <AdminFeedback />

      <form onSubmit={submit} className="mt-6 grid gap-4 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6 md:grid-cols-[1.5fr_1fr_auto] md:items-end">
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">E-mail do professor</span>
          <input className="mr-field px-4 text-sm" onChange={(event) => setEmail(event.target.value)} placeholder="professor@escola.ce.gov.br" required type="email" value={email} />
        </label>
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Escola</span>
          <SchoolSelect value={schoolId} onChange={setSchoolId} includeEmpty="Selecione a escola" onlyActive required />
        </label>
        <button className="mr-button-primary" disabled={busy || !schools.length} type="submit"><PersonAddRounded /> Adicionar</button>
        {!schools.length && <p className="text-sm text-(--mr-orange-ink) md:col-span-3">Cadastre uma escola antes de adicionar professores.</p>}
      </form>

      {pendingInvites.length > 0 && (
        <section className="mt-6 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6">
          <h2 className="text-lg font-black">Convites pendentes</h2>
          <ul className="mt-3 divide-y divide-(--mr-border)/70">
            {pendingInvites.map((invite) => (
              <li key={invite.id} className="flex flex-wrap items-center justify-between gap-3 py-3 text-sm">
                <span><strong>{invite.email}</strong> <span className="text-(--mr-text-subtle)">→ {schoolsById.get(invite.schoolId)?.name || 'escola'}</span></span>
                <button type="button" className="text-sm font-black text-(--mr-danger-ink) hover:underline" onClick={() => void run(() => deleteInvite(invite.id), 'Convite cancelado.')}>Cancelar convite</button>
              </li>
            ))}
          </ul>
        </section>
      )}

      <section className="mt-6 overflow-x-auto rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full min-w-[720px] border-collapse text-left text-sm">
          <thead>
            <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
              <th className="px-5 py-3">Professor</th><th className="px-5 py-3">E-mail</th><th className="px-5 py-3">Escola</th><th className="px-5 py-3" />
            </tr>
          </thead>
          <tbody>
            {teachers.map((teacher) => (
              <tr key={teacher.uid} className="border-b border-(--mr-border)/70 last:border-0">
                <td className="px-5 py-4 font-bold">{teacher.preferredName}{teacher.isAdmin && <span className="ml-2 rounded-full bg-(--mr-accent-soft) px-2 py-0.5 text-[10px] font-black uppercase text-(--mr-accent-ink)">admin</span>}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{teacher.email}</td>
                <td className="px-5 py-4">
                  <SchoolSelect
                    aria-label={`Escola de ${teacher.preferredName}`}
                    value={teacher.schoolId}
                    onChange={(nextSchoolId) => void run(() => setUserSchool(teacher.uid, nextSchoolId), 'Escola do professor atualizada.')}
                    className="min-h-10"
                  />
                </td>
                <td className="px-5 py-4 text-right">
                  {teacher.uid === aluno?.id ? (
                    <span className="text-xs text-(--mr-text-subtle)">Você</span>
                  ) : pendingRevoke === teacher.uid ? (
                    <span className="inline-flex gap-2">
                      <button type="button" className="text-xs font-black text-(--mr-text-muted)" onClick={() => setPendingRevoke(null)}>Cancelar</button>
                      <button type="button" className="rounded-lg bg-(--mr-danger) px-3 py-1 text-xs font-black text-white" onClick={() => { setPendingRevoke(null); void run(() => revokeTeacher(teacher.uid), `${teacher.preferredName} voltou a ser aluno(a).`); }}>Confirmar</button>
                    </span>
                  ) : (
                    <button type="button" className="text-sm font-black text-(--mr-danger-ink) hover:underline" onClick={() => setPendingRevoke(teacher.uid)}>Remover acesso</button>
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {teachers.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhum professor no banco ainda.</p>}
      </section>
      <p className="mt-3 text-xs text-(--mr-text-subtle)">Contas listadas em TEACHER_EMAILS no servidor continuam professoras mesmo se o acesso for removido aqui.</p>
    </div>
  );
}
