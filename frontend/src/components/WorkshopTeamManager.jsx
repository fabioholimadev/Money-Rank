import AddRounded from '@mui/icons-material/AddRounded';
import ContentCopyRounded from '@mui/icons-material/ContentCopyRounded';
import DeleteOutlineRounded from '@mui/icons-material/DeleteOutlineRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import PauseCircleOutlined from '@mui/icons-material/PauseCircleOutlined';
import PlayCircleOutlined from '@mui/icons-material/PlayCircleOutlined';
import QrCode2Rounded from '@mui/icons-material/QrCode2Rounded';
import StopCircleOutlined from '@mui/icons-material/StopCircleOutlined';
import { useEffect, useState } from 'react';
import { QRCodeSVG } from 'qrcode.react';
import {
  createWorkshopTeam,
  deleteWorkshopTeam,
  fetchWorkshopTeams,
} from '../services/teacherWorkshopService';
import { setTeacherCompetitionPeriodStatus } from '../services/teacherCompetitionService';

function workshopPeriod(workshop) {
  if (!workshop) return null;
  return {
    id: workshop.competitionPeriodId,
    name: workshop.periodName || workshop.name,
    status: workshop.periodStatus,
    startsAt: workshop.startsAt,
    endsAt: workshop.endsAt,
  };
}

function activationTarget(period, now = Date.now()) {
  if (!period) return null;
  const startsAt = Date.parse(period.startsAt);
  const endsAt = Date.parse(period.endsAt);
  if (!Number.isFinite(startsAt) || !Number.isFinite(endsAt) || now >= endsAt) return null;
  if (now < startsAt) return period.status === 'DRAFT' ? 'SCHEDULED' : null;
  return ['DRAFT', 'PAUSED', 'SCHEDULED'].includes(period.status) ? 'ACTIVE' : null;
}

export default function WorkshopTeamManager({ workshop, onWorkshopChanged }) {
  const [teams, setTeams] = useState([]);
  const [teamName, setTeamName] = useState('');
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState('');
  const [teamPendingDeletion, setTeamPendingDeletion] = useState(null);
  const [confirmClose, setConfirmClose] = useState(false);
  const [now] = useState(() => Date.now());
  const period = workshopPeriod(workshop);
  const closed = period?.status === 'CLOSED' || (period && Date.parse(period.endsAt) <= now);

  useEffect(() => {
    let cancelled = false;
    if (!workshop?.id) return undefined;
    fetchWorkshopTeams(workshop.id)
      .then((loaded) => { if (!cancelled) setTeams(loaded); })
      .catch((error) => { if (!cancelled) setMessage(error.message); });
    return () => { cancelled = true; };
  }, [workshop?.id]);

  async function changeStatus(status, successMessage) {
    setBusy(true); setMessage('');
    try {
      await setTeacherCompetitionPeriodStatus({ periodId: period.id, status });
      await onWorkshopChanged?.();
      setMessage(successMessage);
      setConfirmClose(false);
    } catch (error) { setMessage(error.message); } finally { setBusy(false); }
  }

  async function addTeam(event) {
    event.preventDefault();
    if (!workshop || teamName.trim().length < 2) return;
    setBusy(true); setMessage('');
    try {
      const team = await createWorkshopTeam(workshop.id, teamName);
      setTeams((current) => [...current, team]);
      setTeamName('');
      await onWorkshopChanged?.();
      setMessage(`Equipe ${team.name} criada.`);
    } catch (error) { setMessage(error.message); } finally { setBusy(false); }
  }

  async function copy(value) {
    await navigator.clipboard.writeText(value);
    setMessage('Código copiado.');
  }

  async function removeTeam(team) {
    if (!workshop || Number(team.memberCount || 0) > 0) return;
    setBusy(true); setMessage('');
    try {
      await deleteWorkshopTeam(workshop.id, team.id);
      setTeams((current) => current.filter((item) => item.id !== team.id));
      setTeamPendingDeletion(null);
      await onWorkshopChanged?.();
      setMessage(`Equipe ${team.name} apagada. O código dela não pode mais ser usado.`);
    } catch (error) { setMessage(error.message); } finally { setBusy(false); }
  }

  if (!workshop) return null;
  const target = activationTarget(period, now);

  return (
    <section className="mt-6 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 sm:p-6">
      <div className="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
        <h3 className="flex items-center gap-2 text-lg font-black text-(--mr-text)">
          <GroupsRounded className="text-(--mr-accent-ink)" /> Equipes e competição
        </h3>
        {!closed && (
          <div className="flex flex-wrap gap-2">
            {target && (
              <button className="inline-flex min-h-11 items-center gap-2 rounded-xl bg-(--mr-accent) px-4 text-sm font-black text-(--mr-on-accent) disabled:opacity-50" disabled={busy} onClick={() => void changeStatus(target, target === 'ACTIVE' ? 'Competição ativada. As atividades estão liberadas.' : 'Competição agendada para o horário de início.')} type="button">
                <PlayCircleOutlined sx={{ fontSize: 19 }} /> {period.status === 'PAUSED' ? 'Retomar' : 'Ativar'} competição
              </button>
            )}
            {period.status === 'ACTIVE' && (
              <button className="inline-flex min-h-11 items-center gap-2 rounded-xl border-2 border-(--mr-orange)/50 px-4 text-sm font-black text-(--mr-orange-ink) disabled:opacity-50" disabled={busy} onClick={() => void changeStatus('PAUSED', 'Competição pausada. Novas rodadas não pontuam até retomar.')} type="button">
                <PauseCircleOutlined sx={{ fontSize: 19 }} /> Pausar
              </button>
            )}
            <button className="inline-flex min-h-11 items-center gap-2 rounded-xl border-2 border-(--mr-border-strong) px-4 text-sm font-black text-(--mr-text-muted) hover:border-(--mr-danger) hover:text-(--mr-danger-ink) disabled:opacity-50" disabled={busy} onClick={() => setConfirmClose((value) => !value)} type="button">
              <StopCircleOutlined sx={{ fontSize: 19 }} /> Encerrar oficina
            </button>
          </div>
        )}
      </div>

      {confirmClose && (
        <div className="mt-4 rounded-2xl border border-(--mr-danger)/40 bg-(--mr-danger-soft) p-4" role="alert">
          <p className="text-sm font-black text-(--mr-danger-ink)">Encerrar a oficina {workshop.name}?</p>
          <p className="mt-1 text-xs leading-5 text-(--mr-text-muted)">O ranking fica congelado e os alunos não pontuam mais. Esta ação não pode ser desfeita.</p>
          <div className="mt-3 flex flex-wrap gap-2">
            <button className="min-h-10 rounded-xl border border-(--mr-border-strong) px-3 text-xs font-black text-(--mr-text)" onClick={() => setConfirmClose(false)} type="button">Cancelar</button>
            <button className="min-h-10 rounded-xl bg-(--mr-danger) px-3 text-xs font-black text-white disabled:opacity-50" disabled={busy} onClick={() => void changeStatus('CLOSED', 'Oficina encerrada. O ranking final está preservado.')} type="button">Confirmar encerramento</button>
          </div>
        </div>
      )}

      {!closed && (
        <form className="mt-5 flex flex-col gap-3 sm:flex-row" onSubmit={addTeam}>
          <input className="mr-field flex-1 px-4 text-sm" disabled={busy} maxLength={60} onChange={(event) => setTeamName(event.target.value)} placeholder="Nome da equipe, ex.: Ada Lovelace" required value={teamName} />
          <button className="mr-button-primary" disabled={busy} type="submit"><AddRounded /> Criar equipe</button>
        </form>
      )}

      <div className="mt-5 grid gap-4 lg:grid-cols-2">
        {teams.map((team) => (
          <article className="grid grid-cols-1 gap-4 rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted) p-4 sm:grid-cols-[1fr_auto]" key={team.id}>
            <div className="min-w-0">
              <h4 className="truncate font-black text-(--mr-text)">{team.name}</h4>
              <p className="mt-1 text-xs text-(--mr-text-muted)">{team.memberCount || 0} participante(s) · {team.capiCoins || 0} CapiCoins</p>
              <button className="mt-3 inline-flex items-center gap-2 rounded-xl border border-(--mr-border-strong) px-3 py-2 font-mono text-lg font-black tracking-[0.2em] text-(--mr-accent-ink)" onClick={() => void copy(team.joinCode)} type="button" title="Copiar código"><ContentCopyRounded sx={{ fontSize: 17 }} /> {team.joinCode}</button>
              <p className="mt-2 flex items-center gap-1 text-[11px] text-(--mr-text-subtle)"><QrCode2Rounded sx={{ fontSize: 16 }} /> O QR abre o cadastro com este código preenchido.</p>
              {Number(team.memberCount || 0) === 0 ? (
                <button
                  className="mt-3 inline-flex min-h-10 items-center gap-2 rounded-xl border border-(--mr-danger)/40 px-3 text-xs font-black text-(--mr-danger-ink) transition hover:bg-(--mr-danger-soft) disabled:cursor-not-allowed disabled:opacity-50"
                  disabled={busy}
                  onClick={() => setTeamPendingDeletion(teamPendingDeletion === team.id ? null : team.id)}
                  type="button"
                >
                  <DeleteOutlineRounded sx={{ fontSize: 18 }} /> Apagar equipe
                </button>
              ) : (
                <p className="mt-3 text-[11px] leading-5 text-(--mr-text-subtle)">Equipes com participantes não podem ser apagadas, preservando o ranking e as respostas.</p>
              )}
            </div>
            <div className="justify-self-start rounded-xl bg-white p-2 sm:justify-self-auto"><QRCodeSVG level="M" size={112} value={team.joinUrl} /></div>
            {teamPendingDeletion === team.id && (
              <div className="rounded-xl border border-(--mr-danger)/40 bg-(--mr-danger-soft) p-3 sm:col-span-2" role="alert">
                <p className="text-sm font-bold text-(--mr-danger-ink)">Apagar a equipe <strong>{team.name}</strong>?</p>
                <p className="mt-1 text-xs leading-5 text-(--mr-text-muted)">O código {team.joinCode} deixará de funcionar. Esta ação não pode ser desfeita.</p>
                <div className="mt-3 flex flex-wrap gap-2">
                  <button className="min-h-10 rounded-xl border border-(--mr-border-strong) px-3 text-xs font-black text-(--mr-text) disabled:opacity-50" disabled={busy} onClick={() => setTeamPendingDeletion(null)} type="button">Cancelar</button>
                  <button className="inline-flex min-h-10 items-center gap-2 rounded-xl bg-(--mr-danger) px-3 text-xs font-black text-white disabled:opacity-50" disabled={busy} onClick={() => void removeTeam(team)} type="button"><DeleteOutlineRounded sx={{ fontSize: 18 }} /> Confirmar exclusão</button>
                </div>
              </div>
            )}
          </article>
        ))}
      </div>
      {teams.length === 0 && <p className="mt-5 rounded-xl border border-dashed border-(--mr-border-strong) p-5 text-center text-sm text-(--mr-text-muted)">Nenhuma equipe criada ainda. Crie as equipes e projete os QR Codes para os alunos entrarem.</p>}
      {message && <p className="mt-4 text-sm font-bold text-(--mr-info-ink)" role="status">{message}</p>}
    </section>
  );
}
