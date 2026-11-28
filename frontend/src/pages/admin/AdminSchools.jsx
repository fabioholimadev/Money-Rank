import AddRounded from '@mui/icons-material/AddRounded';
import EditRounded from '@mui/icons-material/EditRounded';
import { useState } from 'react';
import { AdminFeedback, AdminPageHeader } from '../../components/admin/AdminUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';
import { createSchool, updateSchool } from '../../services/adminService';

const EMPTY_FORM = { name: '', city: '', state: '', active: true };

export default function AdminSchools() {
  const { schools, run } = useAdminWorkspace();
  const [form, setForm] = useState(EMPTY_FORM);
  const [editingId, setEditingId] = useState(null);
  const [busy, setBusy] = useState(false);

  const update = (field) => (event) => setForm((current) => ({ ...current, [field]: event.target.type === 'checkbox' ? event.target.checked : event.target.value }));

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    const result = await run(
      () => (editingId ? updateSchool(editingId, form) : createSchool(form)),
      editingId ? 'Escola atualizada.' : `Escola ${form.name} cadastrada.`,
    );
    setBusy(false);
    if (result) {
      setForm(EMPTY_FORM);
      setEditingId(null);
    }
  }

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader title="Escolas" description="Cadastre as escolas atendidas. Escolas não são apagadas, apenas desativadas, para preservar o histórico de oficinas e rankings." />
      <AdminFeedback />

      <form onSubmit={submit} className="mt-6 grid gap-4 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6 md:grid-cols-[2fr_1.4fr_0.6fr_auto] md:items-end">
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Nome da escola</span>
          <input className="mr-field px-4 text-sm" maxLength={120} minLength={3} onChange={update('name')} placeholder="EEEP Exemplo" required value={form.name} />
        </label>
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Cidade</span>
          <input className="mr-field px-4 text-sm" maxLength={80} onChange={update('city')} placeholder="Fortaleza" value={form.city || ''} />
        </label>
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">UF</span>
          <input className="mr-field px-4 text-sm uppercase" maxLength={2} onChange={update('state')} placeholder="CE" value={form.state || ''} />
        </label>
        <div className="flex flex-wrap gap-2">
          <button className="mr-button-primary" disabled={busy} type="submit">{editingId ? <EditRounded /> : <AddRounded />}{editingId ? 'Salvar' : 'Cadastrar'}</button>
          {editingId && <button className="mr-button-secondary" type="button" onClick={() => { setEditingId(null); setForm(EMPTY_FORM); }}>Cancelar</button>}
        </div>
        {editingId && (
          <label className="flex items-center gap-2 text-sm font-bold text-(--mr-text-soft) md:col-span-4">
            <input type="checkbox" checked={form.active} onChange={update('active')} className="h-4 w-4 accent-(--mr-accent)" /> Escola ativa (aceita novos professores)
          </label>
        )}
      </form>

      <section className="mt-6 overflow-x-auto rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full min-w-[640px] border-collapse text-left text-sm">
          <thead>
            <tr className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
              <th className="px-5 py-3">Escola</th><th className="px-5 py-3">Local</th><th className="px-5 py-3">Professores</th><th className="px-5 py-3">Alunos</th><th className="px-5 py-3">Oficinas</th><th className="px-5 py-3">Situação</th><th className="px-5 py-3" />
            </tr>
          </thead>
          <tbody>
            {schools.map((school) => (
              <tr key={school.id} className="border-b border-(--mr-border)/70 last:border-0">
                <td className="px-5 py-4 font-bold">{school.name}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{[school.city, school.state].filter(Boolean).join(' / ') || '—'}</td>
                <td className="px-5 py-4">{school.teacherCount}</td>
                <td className="px-5 py-4">{school.studentCount}</td>
                <td className="px-5 py-4">{school.workshopCount}</td>
                <td className="px-5 py-4">{school.active ? <span className="text-emerald-300">Ativa</span> : <span className="text-(--mr-text-subtle)">Inativa</span>}</td>
                <td className="px-5 py-4 text-right">
                  <button type="button" className="text-sm font-black text-(--mr-accent-ink) hover:underline" onClick={() => { setEditingId(school.id); setForm({ name: school.name, city: school.city || '', state: school.state || '', active: school.active }); window.scrollTo({ top: 0, behavior: 'smooth' }); }}>Editar</button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {schools.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhuma escola cadastrada.</p>}
      </section>
    </div>
  );
}
