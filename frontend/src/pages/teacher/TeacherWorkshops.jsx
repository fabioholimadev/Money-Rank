import AddRounded from '@mui/icons-material/AddRounded';
import ArrowBackRounded from '@mui/icons-material/ArrowBackRounded';
import Diversity3Rounded from '@mui/icons-material/Diversity3Rounded';
import RefreshRounded from '@mui/icons-material/RefreshRounded';
import { useCallback, useEffect, useMemo, useState } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import WorkshopTeacherDashboard from '../../components/WorkshopTeacherDashboard';
import {
  StatusBadge,
  TeacherError,
  TeacherLoading,
  TeacherPageHeader,
  formatDate,
} from '../../components/teacher/TeacherUi';
import {
  createStandaloneWorkshop,
  fetchTeacherWorkshops,
} from '../../services/teacherWorkshopService';

function toLocalInput(date) {
  const offset = date.getTimezoneOffset();
  return new Date(date.getTime() - offset * 60_000).toISOString().slice(0, 16);
}

function defaultEnd() {
  const end = new Date();
  end.setHours(end.getHours() + 3, 0, 0, 0);
  return toLocalInput(end);
}

function NewWorkshopForm({ onCreated, onCancel }) {
  const [name, setName] = useState('Oficina Ciência Delas');
  const [startNow, setStartNow] = useState(true);
  const [startsAt, setStartsAt] = useState(() => toLocalInput(new Date()));
  const [endsAt, setEndsAt] = useState(defaultEnd);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError('');
    try {
      const workshop = await createStandaloneWorkshop({
        name,
        startNow,
        startsAt: startNow ? undefined : new Date(startsAt).toISOString(),
        endsAt: new Date(endsAt).toISOString(),
      });
      await onCreated(workshop);
    } catch (cause) {
      setError(cause?.message || 'Não foi possível criar a oficina.');
    } finally {
      setBusy(false);
    }
  }

  return (
    <form onSubmit={submit} className="mt-6 rounded-3xl border-2 border-(--mr-accent)/50 bg-(--mr-surface) p-5 sm:p-6">
      <p className="mr-eyebrow">Nova oficina</p>
      <h2 className="mt-1 text-xl font-black text-(--mr-text)">Criar oficina independente</h2>
      <p className="mt-2 text-sm leading-6 text-(--mr-text-muted)">
        A oficina ganha um período só dela: não interfere nos períodos das turmas regulares e pode acontecer ao mesmo tempo que eles.
        Os participantes entram por código ou QR Code de equipe e veem apenas a trilha e o ranking da oficina.
      </p>
      <div className="mt-5 grid gap-4 md:grid-cols-2">
        <label className="block md:col-span-2">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Nome da oficina</span>
          <input className="mr-field px-4 text-sm" maxLength={80} minLength={3} onChange={(event) => setName(event.target.value)} required value={name} />
        </label>
        <fieldset className="md:col-span-2">
          <legend className="mb-2 text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Início</legend>
          <div className="flex flex-wrap gap-2">
            <button type="button" onClick={() => setStartNow(true)} className={`min-h-11 rounded-xl border-2 px-4 text-sm font-black ${startNow ? 'border-(--mr-accent) bg-(--mr-accent-soft) text-(--mr-accent-ink)' : 'border-(--mr-border) text-(--mr-text-muted)'}`}>Começar agora</button>
            <button type="button" onClick={() => setStartNow(false)} className={`min-h-11 rounded-xl border-2 px-4 text-sm font-black ${!startNow ? 'border-(--mr-accent) bg-(--mr-accent-soft) text-(--mr-accent-ink)' : 'border-(--mr-border) text-(--mr-text-muted)'}`}>Agendar</button>
          </div>
        </fieldset>
        {!startNow && (
          <label className="block">
            <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Começa em</span>
            <input className="mr-field px-4 text-sm" onChange={(event) => setStartsAt(event.target.value)} required type="datetime-local" value={startsAt} />
          </label>
        )}
        <label className="block">
          <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Termina em</span>
          <input className="mr-field px-4 text-sm" onChange={(event) => setEndsAt(event.target.value)} required type="datetime-local" value={endsAt} />
        </label>
      </div>
      {error && <p className="mt-4 rounded-xl bg-(--mr-danger-soft) p-3 text-sm font-bold text-(--mr-danger-ink)" role="alert">{error}</p>}
      <div className="mt-5 flex flex-wrap gap-2">
        <button className="mr-button-primary" disabled={busy} type="submit"><AddRounded /> {busy ? 'Criando…' : 'Criar oficina'}</button>
        <button className="mr-button-secondary" disabled={busy} onClick={onCancel} type="button">Cancelar</button>
      </div>
    </form>
  );
}

export default function TeacherWorkshops() {
  const { eventId } = useParams();
  const navigate = useNavigate();
  const [workshops, setWorkshops] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [creating, setCreating] = useState(false);
  const [filter, setFilter] = useState('OPEN');
  const [now] = useState(() => Date.now());

  const load = useCallback(async () => {
    setError('');
    try {
      setWorkshops(await fetchTeacherWorkshops());
    } catch (cause) {
      setError(cause?.message || 'Não foi possível consultar as oficinas.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    let active = true;
    fetchTeacherWorkshops()
      .then((items) => { if (active) setWorkshops(items); })
      .catch((cause) => { if (active) setError(cause?.message || 'Não foi possível consultar as oficinas.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, []);

  const selected = workshops.find((workshop) => workshop.id === eventId) || null;
  const visible = useMemo(() => workshops.filter((workshop) => {
    const open = workshop.periodStatus !== 'CLOSED' && Date.parse(workshop.endsAt) > now;
    return filter === 'ALL' || (filter === 'OPEN' ? open : !open);
  }), [filter, now, workshops]);

  if (eventId) {
    return (
      <div className="text-(--mr-text)">
        <button type="button" onClick={() => navigate('/professor/oficinas')} className="mb-4 inline-flex items-center gap-2 text-sm font-black text-(--mr-text-muted) hover:text-(--mr-accent-ink)">
          <ArrowBackRounded sx={{ fontSize: 18 }} /> Todas as oficinas
        </button>
        {loading && <TeacherLoading />}
        <TeacherError message={error} />
        {!loading && !selected && <TeacherError message="Oficina não encontrada ou sem permissão de acesso." />}
        {selected && (
          <>
            <TeacherPageHeader
              eyebrow={selected.schoolName ? `Oficina · ${selected.schoolName}` : 'Oficina'}
              title={selected.name}
              description={`${formatDate(selected.startsAt)} a ${formatDate(selected.endsAt)} · ${selected.teamCount} equipe(s) · ${selected.participantCount} participante(s)${selected.createdByMe ? '' : ` · criada por ${selected.createdByName || 'outro professor'}`}`}
              actions={<StatusBadge status={selected.periodStatus} />}
            />
            <WorkshopTeacherDashboard key={selected.id} onWorkshopChanged={load} workshop={selected} />
          </>
        )}
      </div>
    );
  }

  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Oficinas"
        description="Eventos com equipes, trilha e ranking próprios, separados do fluxo das turmas regulares."
        actions={(
          <>
            <button type="button" onClick={() => setCreating(true)} className="mr-button-primary text-sm"><AddRounded /> Nova oficina</button>
            <button type="button" onClick={() => { setLoading(true); void load(); }} className="mr-button-secondary text-sm"><RefreshRounded sx={{ fontSize: 18 }} /> Atualizar</button>
          </>
        )}
      />

      {creating && (
        <NewWorkshopForm
          onCancel={() => setCreating(false)}
          onCreated={async (workshop) => {
            setCreating(false);
            await load();
            if (workshop?.id) navigate(`/professor/oficinas/${workshop.id}`);
          }}
        />
      )}

      <TeacherError message={error} />

      <nav aria-label="Filtrar oficinas" className="mt-6 inline-flex max-w-full overflow-x-auto rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted) p-1">
        {[['OPEN', 'Em andamento'], ['CLOSED', 'Encerradas'], ['ALL', 'Todas']].map(([value, label]) => (
          <button key={value} type="button" onClick={() => setFilter(value)} className={`min-h-10 rounded-xl px-4 text-sm font-black ${filter === value ? 'bg-(--mr-accent) text-(--mr-on-accent)' : 'text-(--mr-text-muted) hover:text-(--mr-text)'}`}>{label}</button>
        ))}
      </nav>

      {loading && <TeacherLoading />}
      {!loading && (
        <section className="mt-5 grid gap-4 md:grid-cols-2 xl:grid-cols-3">
          {visible.map((workshop) => (
            <button
              key={workshop.id}
              type="button"
              onClick={() => navigate(`/professor/oficinas/${workshop.id}`)}
              className="rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 text-left transition hover:-translate-y-0.5 hover:border-(--mr-accent)"
            >
              <div className="flex items-start justify-between gap-3">
                <span className="flex h-11 w-11 items-center justify-center rounded-2xl bg-(--mr-accent-soft) text-(--mr-accent-ink)"><Diversity3Rounded /></span>
                <StatusBadge status={workshop.periodStatus} />
              </div>
              <h3 className="mt-4 text-lg font-black text-(--mr-text)">{workshop.name}</h3>
              <p className="mt-1 text-xs text-(--mr-text-subtle)">{formatDate(workshop.startsAt)} a {formatDate(workshop.endsAt)}</p>
              <p className="mt-3 text-sm text-(--mr-text-muted)">{workshop.teamCount} equipe(s) · {workshop.participantCount} participante(s)</p>
              <p className="mt-1 text-xs text-(--mr-text-subtle)">
                {workshop.createdByMe ? 'Criada por você' : `Criada por ${workshop.createdByName || 'outro professor'}`}
                {workshop.periodScope === 'REGULAR' ? ' · vinculada a um período regular (formato antigo)' : ''}
              </p>
            </button>
          ))}
          {visible.length === 0 && (
            <div className="rounded-3xl border border-dashed border-(--mr-border-strong) p-8 text-center text-sm text-(--mr-text-muted) md:col-span-2 xl:col-span-3">
              Nenhuma oficina nesta lista. Use “Nova oficina” para criar a primeira.
            </div>
          )}
        </section>
      )}
    </div>
  );
}
