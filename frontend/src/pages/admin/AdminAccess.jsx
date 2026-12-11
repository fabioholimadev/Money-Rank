import AddRounded from '@mui/icons-material/AddRounded';
import { useEffect, useState } from 'react';
import { AdminFeedback, AdminPageHeader } from '../../components/admin/AdminUi';
import { useAdminWorkspace } from '../../contexts/AdminWorkspaceContext';
import { createEntitlement, endEntitlement, fetchEntitlements } from '../../services/adminService';

const LABEL = 'mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)';
const PRODUCTS = { SYSTEM: 'Sistema', GAME: 'Jogo' };
const DATE = new Intl.DateTimeFormat('pt-BR', { timeZone: 'America/Fortaleza', day: '2-digit', month: '2-digit', year: 'numeric' });
const EMPTY_FORM = { product: 'GAME', owner: 'school', schoolId: '', userUid: '', plan: '', startsAt: '', endsAt: '' };

function formatDate(value) {
  return value ? DATE.format(new Date(value)) : 'sem fim';
}

function isActive(row) {
  const now = Date.now();
  return new Date(row.startsAt).getTime() <= now && (!row.endsAt || new Date(row.endsAt).getTime() > now);
}

export default function AdminAccess() {
  const { schools, run } = useAdminWorkspace();
  const [rows, setRows] = useState([]);
  const [form, setForm] = useState(EMPTY_FORM);
  const [busy, setBusy] = useState(false);
  const [revision, setRevision] = useState(0);

  useEffect(() => {
    let active = true;
    fetchEntitlements().then((result) => { if (active) setRows(result); }).catch(() => {});
    return () => { active = false; };
  }, [revision]);

  const update = (field) => (event) => setForm((current) => ({ ...current, [field]: event.target.value }));
  const schoolName = (id) => schools.find((school) => school.id === id)?.name || 'Escola';

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    const input = { product: form.product, plan: form.plan.trim() || undefined, startsAt: form.startsAt || undefined, endsAt: form.endsAt || undefined };
    if (form.owner === 'school') input.schoolId = form.schoolId;
    else input.userUid = form.userUid.trim();
    const result = await run(() => createEntitlement(input), `Acesso ao ${PRODUCTS[form.product].toLowerCase()} liberado.`);
    setBusy(false);
    if (result) {
      setForm(EMPTY_FORM);
      setRevision((value) => value + 1);
    }
  }

  async function end(row) {
    if (!window.confirm('Encerrar este acesso agora?')) return;
    if (await run(() => endEntitlement(row.id), 'Acesso encerrado.')) setRevision((value) => value + 1);
  }

  return (
    <div className="text-(--mr-text)">
      <AdminPageHeader
        title="Acessos"
        description="O sistema e o jogo são produtos separados. Hoje o sistema fica aberto a todos; o jogo só aparece para escolas ou pessoas com acesso ativo. Use o plano para anotar o contrato (ex.: piloto, anual)."
      />
      <AdminFeedback />

      <form onSubmit={submit} className="mt-6 grid gap-4 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6 md:grid-cols-3">
        <label className="block"><span className={LABEL}>Produto</span>
          <select className="mr-field px-4 text-sm" value={form.product} onChange={update('product')}>
            {Object.entries(PRODUCTS).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select>
        </label>
        <label className="block"><span className={LABEL}>Para</span>
          <select className="mr-field px-4 text-sm" value={form.owner} onChange={update('owner')}>
            <option value="school">Uma escola inteira</option>
            <option value="user">Uma pessoa (UID)</option>
          </select>
        </label>
        {form.owner === 'school' ? (
          <label className="block"><span className={LABEL}>Escola</span>
            <select className="mr-field px-4 text-sm" required value={form.schoolId} onChange={update('schoolId')}>
              <option value="">Selecione…</option>
              {schools.map((school) => <option key={school.id} value={school.id}>{school.name}</option>)}
            </select>
          </label>
        ) : (
          <label className="block"><span className={LABEL}>UID do usuário</span>
            <input className="mr-field px-4 text-sm" maxLength={128} required value={form.userUid} onChange={update('userUid')} />
          </label>
        )}
        <label className="block"><span className={LABEL}>Plano (opcional)</span>
          <input className="mr-field px-4 text-sm" maxLength={40} placeholder="Piloto ETE" value={form.plan} onChange={update('plan')} />
        </label>
        <label className="block"><span className={LABEL}>Começa em</span>
          <input className="mr-field px-4 text-sm" type="date" value={form.startsAt} onChange={update('startsAt')} />
        </label>
        <label className="block"><span className={LABEL}>Termina em (opcional)</span>
          <input className="mr-field px-4 text-sm" type="date" value={form.endsAt} onChange={update('endsAt')} />
        </label>
        <div className="md:col-span-3">
          <button className="mr-button-primary" disabled={busy} type="submit"><AddRounded /> Liberar acesso</button>
        </div>
      </form>

      <section className="mt-6 overflow-x-auto rounded-3xl border border-(--mr-border) bg-(--mr-surface)">
        <table className="w-full text-left text-sm">
          <thead className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
            <tr><th className="px-5 py-3">Produto</th><th className="px-5 py-3">Para</th><th className="px-5 py-3">Plano</th><th className="px-5 py-3">Período</th><th className="px-5 py-3" /></tr>
          </thead>
          <tbody>
            {rows.map((row) => (
              <tr key={row.id} className={`border-b border-(--mr-border)/70 last:border-0 ${isActive(row) ? '' : 'opacity-50'}`}>
                <td className="px-5 py-4 font-black">{PRODUCTS[row.product] || row.product}</td>
                <td className="px-5 py-4">{row.schoolId ? schoolName(row.schoolId) : <code className="text-xs">{row.userUid}</code>}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{row.plan || '—'}</td>
                <td className="px-5 py-4 text-(--mr-text-muted)">{formatDate(row.startsAt)} a {formatDate(row.endsAt)}</td>
                <td className="px-5 py-4 text-right">
                  {isActive(row) ? <button className="mr-button-secondary min-h-9 px-3 text-xs" type="button" onClick={() => end(row)}>Encerrar</button> : <span className="text-xs font-bold">encerrado</span>}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
        {rows.length === 0 && <p className="p-8 text-center text-sm text-(--mr-text-muted)">Nenhum acesso concedido ainda.</p>}
      </section>
    </div>
  );
}
