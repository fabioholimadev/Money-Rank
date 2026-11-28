/* eslint-disable react-refresh/only-export-components */
import PauseCircleOutlined from '@mui/icons-material/PauseCircleOutlined';
import PlayCircleOutlined from '@mui/icons-material/PlayCircleOutlined';
import RefreshRounded from '@mui/icons-material/RefreshRounded';
import WarningAmber from '@mui/icons-material/WarningAmber';
import CompetitionPeriodManager from '../CompetitionPeriodManager';
import { useTeacherWorkspace } from '../../contexts/TeacherWorkspaceContext';
import {
  createTeacherCompetitionPeriod,
  deleteTeacherCompetitionPeriod,
  setTeacherCompetitionPeriodStatus,
  updateTeacherCompetitionPeriod,
} from '../../services/teacherCompetitionService';

export const PERIOD_STATUS = {
  DRAFT: { label: 'Rascunho', style: 'border-(--mr-border-strong) text-(--mr-text-soft)' },
  SCHEDULED: { label: 'Agendado', style: 'border-(--mr-info)/40 text-(--mr-info-ink)' },
  ACTIVE: { label: 'Ativo', style: 'border-emerald-500/40 text-emerald-300' },
  PAUSED: { label: 'Pausado', style: 'border-(--mr-orange)/40 text-(--mr-orange-ink)' },
  CLOSED: { label: 'Encerrado', style: 'border-(--mr-border-strong) text-(--mr-text-muted)' },
};

const NUMBER_FORMATTER = new Intl.NumberFormat('pt-BR');
const DATE_FORMATTER = new Intl.DateTimeFormat('pt-BR', {
  timeZone: 'America/Fortaleza', day: '2-digit', month: '2-digit', year: 'numeric', hour: '2-digit', minute: '2-digit',
});
const DATE_TIME_FORMATTER = new Intl.DateTimeFormat('pt-BR', {
  timeZone: 'America/Fortaleza', day: '2-digit', month: '2-digit', hour: '2-digit', minute: '2-digit',
});

export function formatNumber(value) {
  return NUMBER_FORMATTER.format(Number(value) || 0);
}

export function formatDate(value) {
  return value ? DATE_FORMATTER.format(new Date(value)) : '—';
}

export function formatDateTime(value) {
  return value ? DATE_TIME_FORMATTER.format(new Date(value)) : 'Sem atividade';
}

export function StatusBadge({ status }) {
  const config = PERIOD_STATUS[status] || PERIOD_STATUS.DRAFT;
  return <span className={`inline-flex rounded-full border px-3 py-1 text-xs font-black ${config.style}`}>{config.label}</span>;
}

export function TeacherPageHeader({ eyebrow = 'Área do professor', title, description, actions }) {
  return (
    <header className="flex flex-col gap-5 border-b border-(--mr-border) pb-6 lg:flex-row lg:items-end lg:justify-between">
      <div className="min-w-0">
        <p className="mr-eyebrow">{eyebrow}</p>
        <h1 className="mt-2 text-3xl font-black tracking-tight text-(--mr-text) sm:text-4xl">{title}</h1>
        {description && <p className="mt-2 max-w-2xl text-sm leading-6 text-(--mr-text-muted)">{description}</p>}
      </div>
      {actions && <div className="flex shrink-0 flex-wrap gap-2">{actions}</div>}
    </header>
  );
}

export function ProgressBar({ value, color = 'bg-(--mr-accent)', label }) {
  const safeValue = Math.min(Math.max(Number(value) || 0, 0), 100);
  return (
    <div>
      <div className="mb-1.5 flex items-center justify-between text-xs">
        <span className="text-(--mr-text-muted)">{label}</span>
        <span className="font-black text-(--mr-text)">{safeValue}%</span>
      </div>
      <div className="h-2 overflow-hidden rounded-full bg-(--mr-surface-sunken)">
        <div className={`h-full rounded-full transition-all ${color}`} style={{ width: `${safeValue}%` }} />
      </div>
    </div>
  );
}

export function SummaryCard({ Icon, label, value, detail, accent = 'bg-(--mr-accent-soft) text-(--mr-accent-ink)' }) {
  return (
    <article className="rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-5">
      <div className={`mb-4 inline-flex rounded-xl p-2.5 ${accent}`}>
        <Icon sx={{ fontSize: 22 }} aria-hidden="true" />
      </div>
      <p className="text-2xl font-black tracking-tight text-(--mr-text)">{value}</p>
      <p className="mt-1 text-sm font-bold text-(--mr-text-soft)">{label}</p>
      {detail && <p className="mt-1 text-xs text-(--mr-text-subtle)">{detail}</p>}
    </article>
  );
}

export function TeacherEmptyState({ title, message, action }) {
  return (
    <section className="mt-8 rounded-3xl border border-dashed border-(--mr-border-strong) bg-(--mr-surface) p-8 text-center">
      <WarningAmber className="text-(--mr-accent-ink)" sx={{ fontSize: 42 }} aria-hidden="true" />
      <h2 className="mt-3 text-xl font-black text-(--mr-text)">{title}</h2>
      <p className="mx-auto mt-2 max-w-xl text-sm leading-6 text-(--mr-text-muted)">{message}</p>
      {action && <div className="mt-5 flex justify-center">{action}</div>}
    </section>
  );
}

export function TeacherError({ message }) {
  if (!message) return null;
  return (
    <div role="alert" className="mt-5 rounded-2xl border border-(--mr-danger)/40 bg-(--mr-danger-soft) p-4 text-sm font-semibold text-(--mr-danger-ink)">
      {message}
    </div>
  );
}

export function TeacherLoading() {
  return (
    <div role="status" className="flex min-h-64 items-center justify-center">
      <span className="h-10 w-10 animate-spin rounded-full border-4 border-(--mr-border) border-t-(--mr-accent)" aria-label="Carregando" />
    </div>
  );
}

export function RefreshButton() {
  const { refresh, isLoadingPeriods, isLoadingDashboard } = useTeacherWorkspace();
  return (
    <button type="button" onClick={() => void refresh()} disabled={isLoadingPeriods || isLoadingDashboard} className="mr-button-secondary text-sm disabled:opacity-50">
      <RefreshRounded sx={{ fontSize: 18 }} aria-hidden="true" /> Atualizar
    </button>
  );
}

// Seletor do período regular compartilhado pelas abas de acompanhamento.
export function PeriodSelectorBar({ showManager = false }) {
  const {
    periods,
    selectedPeriod,
    selectedPeriodId,
    setSelectedPeriodId,
    isLoadingPeriods,
    isChangingStatus,
    toggleSelectedPeriod,
    handlePeriodChanged,
  } = useTeacherWorkspace();

  return (
    <section className="mt-6 grid gap-4 rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-5 lg:grid-cols-[minmax(0,1fr)_auto] lg:items-end">
      <label className="block">
        <span className="mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)">Período das turmas regulares</span>
        <select
          value={selectedPeriodId}
          onChange={(event) => setSelectedPeriodId(event.target.value)}
          disabled={isLoadingPeriods || periods.length === 0}
          className="mr-field px-4 text-sm font-bold disabled:opacity-50"
        >
          {periods.length === 0 && <option value="">Nenhum período</option>}
          {periods.map((period) => (
            <option key={period.id} value={period.id}>
              {period.name} · {formatDate(period.startsAt)} a {formatDate(period.endsAt)}
              {period.recognizedByApi ? ' · em vigor' : ''}
            </option>
          ))}
        </select>
      </label>
      <div className="flex flex-wrap items-center gap-3 lg:justify-end">
        {selectedPeriod && <StatusBadge status={selectedPeriod.status} />}
        {selectedPeriod && <span className="text-xs text-(--mr-text-subtle)">Horário de Fortaleza</span>}
        {selectedPeriod && selectedPeriod.status !== 'CLOSED' && (
          <button
            className={`inline-flex min-h-11 items-center gap-2 rounded-xl border-2 px-4 text-sm font-black transition disabled:opacity-50 ${selectedPeriod.status === 'ACTIVE' ? 'border-(--mr-orange)/40 text-(--mr-orange-ink) hover:border-(--mr-orange)' : 'border-(--mr-accent)/50 text-(--mr-accent-ink) hover:border-(--mr-accent)'}`}
            disabled={isChangingStatus}
            onClick={() => void toggleSelectedPeriod()}
            type="button"
          >
            {selectedPeriod.status === 'ACTIVE' ? <PauseCircleOutlined sx={{ fontSize: 19 }} /> : <PlayCircleOutlined sx={{ fontSize: 19 }} />}
            {selectedPeriod.status === 'ACTIVE' ? 'Pausar período' : 'Ativar período'}
          </button>
        )}
        {showManager && (
          <CompetitionPeriodManager
            periods={periods}
            selectedPeriod={selectedPeriod}
            onCreate={createTeacherCompetitionPeriod}
            onDelete={deleteTeacherCompetitionPeriod}
            onUpdate={updateTeacherCompetitionPeriod}
            onStatusChange={setTeacherCompetitionPeriodStatus}
            onChanged={handlePeriodChanged}
          />
        )}
      </div>
    </section>
  );
}
