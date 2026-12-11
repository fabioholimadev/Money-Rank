import { useCallback, useEffect, useState } from 'react';
import AddRounded from '@mui/icons-material/AddRounded';
import { useAuth } from '../../contexts/AuthContext';
import { TeacherError, TeacherPageHeader } from '../../components/teacher/TeacherUi';
import {
  ClassRankingTable, PrizeList, StudentRankingTable, seasonSubtitle,
} from '../../components/school/SchoolRankingTables';
import {
  CADENCE_LABELS, SCORING_LABELS, SEASON_STATUS,
  createNextSchoolSeason, createSchoolClass, createSchoolSeason, deleteSchoolSeason,
  fetchSchoolClasses, fetchSchoolSeasonRanking, fetchSchoolSeasons, schoolErrorMessage,
  setSchoolSeasonStatus, updateSchoolClass,
} from '../../services/schoolRankingService';

const LABEL = 'mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)';

function todayInFortaleza() {
  return new Intl.DateTimeFormat('en-CA', { timeZone: 'America/Fortaleza' }).format(new Date());
}

function Panel({ eyebrow, title, children, className = '' }) {
  return (
    <section className={`mr-surface p-5 sm:p-6 ${className}`}>
      {eyebrow && <p className="mr-eyebrow">{eyebrow}</p>}
      {title && <h2 className="mt-1 text-xl font-black text-(--mr-text)">{title}</h2>}
      {children}
    </section>
  );
}

function ClassForm({ initial, onSubmit, onCancel, busy }) {
  const [name, setName] = useState(initial?.name || '');
  const [grade, setGrade] = useState(initial?.grade || '');
  const [shift, setShift] = useState(initial?.shift || '');
  return (
    <form
      className="mt-4 grid gap-3 sm:grid-cols-[2fr_1fr_1fr_auto] sm:items-end"
      onSubmit={(event) => { event.preventDefault(); onSubmit({ name: name.trim(), grade: grade.trim(), shift: shift.trim() }); }}
    >
      <label className="block"><span className={LABEL}>Turma</span>
        <input className="mr-field px-4 text-sm" maxLength={60} minLength={2} placeholder="3º DS A" required value={name} onChange={(event) => setName(event.target.value)} />
      </label>
      <label className="block"><span className={LABEL}>Série</span>
        <input className="mr-field px-4 text-sm" maxLength={40} placeholder="3º ano" value={grade} onChange={(event) => setGrade(event.target.value)} />
      </label>
      <label className="block"><span className={LABEL}>Turno</span>
        <input className="mr-field px-4 text-sm" maxLength={20} placeholder="Integral" value={shift} onChange={(event) => setShift(event.target.value)} />
      </label>
      <div className="flex gap-2">
        <button className="mr-button-primary text-sm" disabled={busy} type="submit">{initial ? 'Salvar' : <><AddRounded sx={{ fontSize: 18 }} /> Adicionar</>}</button>
        {onCancel && <button className="mr-button-secondary text-sm" disabled={busy} type="button" onClick={onCancel}>Cancelar</button>}
      </div>
    </form>
  );
}

function ClassesSection({ schoolId }) {
  const [classes, setClasses] = useState([]);
  const [editingId, setEditingId] = useState(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  const load = useCallback(() => fetchSchoolClasses(schoolId, { includeInactive: true })
    .then(setClasses)
    .catch((loadError) => setError(schoolErrorMessage(loadError, 'Não foi possível carregar as turmas.'))), [schoolId]);

  useEffect(() => {
    let active = true;
    fetchSchoolClasses(schoolId, { includeInactive: true })
      .then((rows) => { if (active) setClasses(rows); })
      .catch((loadError) => { if (active) setError(schoolErrorMessage(loadError, 'Não foi possível carregar as turmas.')); });
    return () => { active = false; };
  }, [schoolId]);

  async function run(action) {
    setBusy(true);
    setError('');
    try {
      await action();
      setEditingId(null);
      await load();
    } catch (actionError) {
      setError(schoolErrorMessage(actionError));
    } finally {
      setBusy(false);
    }
  }

  return (
    <Panel eyebrow="Turmas" title="Turmas da escola">
      <p className="mt-2 text-sm text-(--mr-text-muted)">O aluno escolhe a própria turma no ranking. Turmas desativadas somem da lista de escolha e do ranking, mas o histórico fica.</p>
      <ClassForm busy={busy} onSubmit={(input) => run(() => createSchoolClass(schoolId, input))} />
      <TeacherError message={error} />
      <div className="mt-5 overflow-x-auto">
        <table className="w-full text-left text-sm">
          <thead className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
            <tr><th className="px-3 py-3">Turma</th><th className="px-3 py-3">Série</th><th className="px-3 py-3">Turno</th><th className="px-3 py-3 text-center">Alunos</th><th className="px-3 py-3 text-right">Ações</th></tr>
          </thead>
          <tbody>
            {classes.map((row) => (editingId === row.id ? (
              <tr key={row.id}><td colSpan={5} className="px-3 pb-3">
                <ClassForm busy={busy} initial={row} onCancel={() => setEditingId(null)} onSubmit={(input) => run(() => updateSchoolClass(schoolId, row.id, input))} />
              </td></tr>
            ) : (
              <tr key={row.id} className={`border-b border-(--mr-border)/60 last:border-0 ${row.active ? '' : 'opacity-50'}`}>
                <td className="px-3 py-3 font-black">{row.name}{!row.active && <span className="ml-2 text-xs font-bold text-(--mr-text-muted)">desativada</span>}</td>
                <td className="px-3 py-3 text-(--mr-text-muted)">{row.grade || '—'}</td>
                <td className="px-3 py-3 text-(--mr-text-muted)">{row.shift || '—'}</td>
                <td className="px-3 py-3 text-center font-bold">{row.students ?? 0}</td>
                <td className="px-3 py-3 text-right">
                  <div className="flex justify-end gap-2">
                    <button className="mr-button-secondary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => setEditingId(row.id)}>Editar</button>
                    <button className="mr-button-secondary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => run(() => updateSchoolClass(schoolId, row.id, { active: !row.active }))}>{row.active ? 'Desativar' : 'Reativar'}</button>
                  </div>
                </td>
              </tr>
            )))}
          </tbody>
        </table>
        {classes.length === 0 && <p className="p-6 text-center text-sm text-(--mr-text-muted)">Nenhuma turma cadastrada. Adicione a primeira acima.</p>}
      </div>
    </Panel>
  );
}

const EMPTY_PRIZE = { target: 'STUDENT', position: 1, description: '' };

function SeasonForm({ onSubmit, onCancel, busy }) {
  const [cadence, setCadence] = useState('MONTHLY');
  const [startsAt, setStartsAt] = useState(todayInFortaleza());
  const [endsAt, setEndsAt] = useState('');
  const [name, setName] = useState('');
  const [classScoring, setClassScoring] = useState('AVERAGE');
  const [activate, setActivate] = useState(true);
  const [prizes, setPrizes] = useState([{ ...EMPTY_PRIZE, target: 'CLASS' }, { ...EMPTY_PRIZE }]);

  function updatePrize(index, patch) {
    setPrizes((current) => current.map((prize, i) => (i === index ? { ...prize, ...patch } : prize)));
  }

  function submit(event) {
    event.preventDefault();
    const input = {
      cadence, startsAt, classScoring, activate,
      prizes: prizes.filter((prize) => prize.description.trim()).map((prize) => ({ ...prize, position: Number(prize.position), description: prize.description.trim() })),
    };
    if (cadence === 'CUSTOM') input.endsAt = endsAt;
    if (name.trim()) input.name = name.trim();
    onSubmit(input);
  }

  return (
    <form className="mt-5 border-t-2 border-(--mr-border) pt-5" onSubmit={submit}>
      <div className="grid gap-4 md:grid-cols-3">
        <label className="block"><span className={LABEL}>Duração</span>
          <select className="mr-field px-4 text-sm" value={cadence} onChange={(event) => setCadence(event.target.value)}>
            {Object.entries(CADENCE_LABELS).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select>
        </label>
        <label className="block"><span className={LABEL}>Começa em</span>
          <input className="mr-field px-4 text-sm" required type="date" value={startsAt} onChange={(event) => setStartsAt(event.target.value)} />
        </label>
        {cadence === 'CUSTOM' ? (
          <label className="block"><span className={LABEL}>Termina em</span>
            <input className="mr-field px-4 text-sm" required type="date" value={endsAt} onChange={(event) => setEndsAt(event.target.value)} />
          </label>
        ) : (
          <p className="self-end pb-3 text-xs text-(--mr-text-muted)">Semana, mês e trimestre começam no início do período que contém a data.</p>
        )}
        <label className="block md:col-span-2"><span className={LABEL}>Nome (opcional)</span>
          <input className="mr-field px-4 text-sm" maxLength={80} placeholder="Gerado pela data se ficar vazio" value={name} onChange={(event) => setName(event.target.value)} />
        </label>
        <label className="block"><span className={LABEL}>Pontuação da turma</span>
          <select className="mr-field px-4 text-sm" value={classScoring} onChange={(event) => setClassScoring(event.target.value)}>
            {Object.entries(SCORING_LABELS).map(([value, label]) => <option key={value} value={value}>{label}</option>)}
          </select>
        </label>
      </div>

      <fieldset className="mt-5">
        <legend className={LABEL}>Prêmios</legend>
        <div className="space-y-2">
          {prizes.map((prize, index) => (
            <div key={index} className="grid gap-2 sm:grid-cols-[9rem_6rem_1fr_auto]">
              <select aria-label="Para quem" className="mr-field px-3 text-sm" value={prize.target} onChange={(event) => updatePrize(index, { target: event.target.value })}>
                <option value="CLASS">Turma</option>
                <option value="STUDENT">Aluno</option>
              </select>
              <input aria-label="Posição" className="mr-field px-3 text-sm" min={1} max={50} type="number" value={prize.position} onChange={(event) => updatePrize(index, { position: event.target.value })} />
              <input aria-label="Descrição do prêmio" className="mr-field px-3 text-sm" maxLength={160} placeholder={prize.target === 'CLASS' ? 'Ex.: passeio da turma' : 'Ex.: vale-livro'} value={prize.description} onChange={(event) => updatePrize(index, { description: event.target.value })} />
              <button className="mr-button-secondary min-h-11 px-3 text-xs" type="button" onClick={() => setPrizes((current) => current.filter((_, i) => i !== index))}>Remover</button>
            </div>
          ))}
        </div>
        <button className="mt-2 text-sm font-black text-(--mr-accent-ink)" type="button" onClick={() => setPrizes((current) => [...current, { ...EMPTY_PRIZE, position: current.length + 1 }])}>+ Adicionar prêmio</button>
      </fieldset>

      <label className="mt-4 flex items-center gap-2 text-sm font-bold">
        <input checked={activate} type="checkbox" onChange={(event) => setActivate(event.target.checked)} /> Ativar já (senão fica em rascunho)
      </label>
      <div className="mt-5 flex flex-wrap gap-2">
        <button className="mr-button-primary text-sm" disabled={busy} type="submit">{busy ? 'Criando…' : 'Criar temporada'}</button>
        <button className="mr-button-secondary text-sm" disabled={busy} type="button" onClick={onCancel}>Cancelar</button>
      </div>
    </form>
  );
}

function SeasonCard({ season, isCurrent, busy, onAction, onView, isViewing }) {
  return (
    <article className={`border-2 p-4 ${isCurrent ? 'border-(--mr-accent)' : 'border-(--mr-border)'}`}>
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h3 className="font-black text-(--mr-text)">{season.name}{isCurrent && <span className="ml-2 text-xs text-(--mr-accent-ink)">em vigor</span>}</h3>
          <p className="mt-1 text-xs text-(--mr-text-muted)">{seasonSubtitle(season)}</p>
        </div>
        <span className="border-2 border-(--mr-border) px-2 py-0.5 text-xs font-black">{SEASON_STATUS[season.status] || season.status}</span>
      </div>
      <PrizeList prizes={season.prizes} />
      <div className="mt-4 flex flex-wrap gap-2">
        {season.status !== 'DRAFT' && <button className="mr-button-secondary min-h-9 px-3 text-xs" type="button" onClick={onView}>{isViewing ? 'Fechar ranking' : 'Ver ranking'}</button>}
        {season.status === 'DRAFT' && <button className="mr-button-primary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => onAction('activate')}>Ativar</button>}
        {season.status === 'DRAFT' && <button className="mr-button-secondary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => onAction('delete')}>Apagar</button>}
        {season.status === 'ACTIVE' && <button className="mr-button-secondary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => onAction('close')}>Encerrar e premiar</button>}
        {season.status !== 'DRAFT' && <button className="mr-button-secondary min-h-9 px-3 text-xs" disabled={busy} type="button" onClick={() => onAction('next')}>Criar próxima</button>}
      </div>
    </article>
  );
}

function SeasonsSection({ schoolId }) {
  const [data, setData] = useState({ seasons: [], currentSeasonId: null });
  const [creating, setCreating] = useState(false);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const [viewing, setViewing] = useState(null);

  const load = useCallback(() => fetchSchoolSeasons(schoolId)
    .then(setData)
    .catch((loadError) => setError(schoolErrorMessage(loadError, 'Não foi possível carregar as temporadas.'))), [schoolId]);

  useEffect(() => {
    let active = true;
    fetchSchoolSeasons(schoolId)
      .then((result) => { if (active) setData(result); })
      .catch((loadError) => { if (active) setError(schoolErrorMessage(loadError, 'Não foi possível carregar as temporadas.')); });
    return () => { active = false; };
  }, [schoolId]);

  async function run(action) {
    setBusy(true);
    setError('');
    try {
      await action();
      await load();
      return true;
    } catch (actionError) {
      setError(schoolErrorMessage(actionError));
      return false;
    } finally {
      setBusy(false);
    }
  }

  async function handleAction(season, action) {
    if (action === 'close' && !window.confirm(`Encerrar "${season.name}"? O resultado fica congelado e não muda mais.`)) return;
    if (action === 'delete' && !window.confirm(`Apagar o rascunho "${season.name}"?`)) return;
    await run(() => ({
      activate: () => setSchoolSeasonStatus(schoolId, season.id, 'ACTIVE'),
      close: () => setSchoolSeasonStatus(schoolId, season.id, 'CLOSED'),
      next: () => createNextSchoolSeason(schoolId, season.id),
      delete: () => deleteSchoolSeason(schoolId, season.id),
    }[action]()));
    if (viewing?.season?.id === season.id) setViewing(null);
  }

  async function toggleRanking(season) {
    if (viewing?.season?.id === season.id) { setViewing(null); return; }
    setError('');
    try {
      setViewing(await fetchSchoolSeasonRanking(schoolId, season.id));
    } catch (loadError) {
      setError(schoolErrorMessage(loadError, 'Não foi possível carregar o ranking.'));
    }
  }

  return (
    <Panel eyebrow="Ranking da escola" title="Temporadas">
      <p className="mt-2 text-sm text-(--mr-text-muted)">
        As turmas e os alunos da escola competem pelas moedas ganhas na trilha durante a temporada. Oficinas não contam.
        Só uma temporada fica ativa por vez. Ao encerrar, o resultado fica guardado.
      </p>
      {!creating && <button className="mr-button-primary mt-4 text-sm" type="button" onClick={() => setCreating(true)}><AddRounded sx={{ fontSize: 18 }} /> Nova temporada</button>}
      {creating && (
        <SeasonForm busy={busy} onCancel={() => setCreating(false)} onSubmit={async (input) => {
          if (await run(() => createSchoolSeason(schoolId, input))) setCreating(false);
        }} />
      )}
      <TeacherError message={error} />
      <div className="mt-5 space-y-3">
        {data.seasons.map((season) => (
          <div key={season.id}>
            <SeasonCard
              busy={busy}
              isCurrent={season.id === data.currentSeasonId}
              isViewing={viewing?.season?.id === season.id}
              season={season}
              onAction={(action) => handleAction(season, action)}
              onView={() => toggleRanking(season)}
            />
            {viewing?.season?.id === season.id && (
              <div className="grid gap-4 border-2 border-t-0 border-(--mr-border) p-4 lg:grid-cols-2">
                <div><h4 className="mb-2 font-black">Turmas</h4><ClassRankingTable rows={viewing.classRanking} scoring={season.classScoring} /></div>
                <div><h4 className="mb-2 font-black">Alunos ({viewing.participants || 0})</h4><StudentRankingTable rows={viewing.individualRanking} limit={100} /></div>
              </div>
            )}
          </div>
        ))}
        {data.seasons.length === 0 && <p className="p-6 text-center text-sm text-(--mr-text-muted)">Nenhuma temporada ainda. Crie a primeira para abrir o ranking da escola.</p>}
      </div>
    </Panel>
  );
}

export default function TeacherSchoolRanking() {
  const { aluno } = useAuth();
  const schoolId = aluno?.school_id || '';
  return (
    <div className="flex flex-col gap-6 text-(--mr-text)">
      <TeacherPageHeader
        title="Turmas e ranking"
        description={aluno?.school_name ? `Turmas e temporadas do ranking de ${aluno.school_name}.` : 'Cadastre as turmas e defina as temporadas do ranking da escola.'}
      />
      {!schoolId ? (
        <p className="mr-surface p-6 text-sm text-(--mr-text-muted)">Sua conta ainda não está vinculada a uma escola. Peça ao administrador para vincular você em Admin › Escolas.</p>
      ) : (
        <>
          <ClassesSection schoolId={schoolId} />
          <SeasonsSection schoolId={schoolId} />
        </>
      )}
    </div>
  );
}
