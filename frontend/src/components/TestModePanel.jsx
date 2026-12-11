import { useEffect, useState } from 'react';
import DeleteSweep from '@mui/icons-material/DeleteSweep';
import Science from '@mui/icons-material/Science';
import VisibilityRounded from '@mui/icons-material/VisibilityRounded';
import StopCircleOutlined from '@mui/icons-material/StopCircleOutlined';
import { useNavigate } from 'react-router-dom';
import {
  activateTeacherTestMode,
  cleanTeacherTestModeData,
  endTeacherTestMode,
  fetchTeacherTestMode,
} from '../services/testModeService';

const DATE_TIME = new Intl.DateTimeFormat('pt-BR', {
  timeZone: 'America/Fortaleza',
  dateStyle: 'short',
  timeStyle: 'short',
});

const ACTIVITIES = [
  [1, 'Perigo Doce'],
  [2, 'Custo do Vício'],
  [3, 'Ilusão do Dinheiro'],
  [4, 'Engenharia do Desejo'],
];

export default function TestModePanel() {
  const navigate = useNavigate();
  const [durationMinutes, setDurationMinutes] = useState(60);
  const [testRun, setTestRun] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    let mounted = true;
    fetchTeacherTestMode()
      .then((result) => { if (mounted) setTestRun(result.testRun); })
      .catch((cause) => { if (mounted) setError(cause.message); })
      .finally(() => { if (mounted) setLoading(false); });
    return () => { mounted = false; };
  }, []);

  async function run(action) {
    setLoading(true);
    setError('');
    try {
      setTestRun(await action());
    } catch (cause) {
      setError(cause?.message || 'Não foi possível alterar o modo de teste.');
    } finally {
      setLoading(false);
    }
  }

  const active = testRun?.active === true;
  const canClean = ['ENDED', 'EXPIRED'].includes(testRun?.status);

  return (
    <section className="mt-6 rounded-3xl border border-(--mr-info)/25 bg-(--mr-info)/5 p-5 sm:p-6">
      <div className="flex flex-col gap-4 lg:flex-row lg:items-start lg:justify-between">
        <div>
          <p className="text-xs font-black uppercase tracking-[0.22em] text-(--mr-info-ink)">Validação isolada</p>
          <h2 className="mt-1 text-xl font-black">Modo de teste do professor</h2>
          <p className="mt-2 max-w-3xl text-sm leading-6 text-(--mr-text-muted)">
            Acesso exclusivo desta conta de professor. As sessões usam o banco pedagógico real,
            mas recebem <code>is_test</code> e <code>test_run_id</code>; não alteram saldo,
            progresso nem ranking oficial.
          </p>
        </div>
        <span className={`rounded-full border-2 px-3 py-1 text-xs font-black ${active ? 'border-(--mr-info) text-(--mr-info-ink)' : 'border-(--mr-border-strong) text-(--mr-text-muted)'}`}>
          {active ? 'Modo de teste ativo' : testRun?.status === 'CLEANED' ? 'Dados limpos' : 'Modo de teste inativo'}
        </span>
      </div>

      {!active && !canClean && (
        <div className="mt-5 flex flex-wrap items-end gap-3">
          <label>
            <span className="mb-1 block text-xs font-black uppercase text-(--mr-text-subtle)">Duração (minutos)</span>
            <input type="number" min="5" max="120" value={durationMinutes} onChange={(event) => setDurationMinutes(Number(event.target.value))} className="min-h-11 w-36 rounded-xl border border-(--mr-border-strong) bg-(--mr-canvas) px-3" />
          </label>
          <button type="button" disabled={loading} onClick={() => run(() => activateTeacherTestMode(durationMinutes))} className="inline-flex min-h-11 items-center gap-2 rounded-xl bg-(--mr-accent) px-4 text-sm font-black text-(--mr-on-accent) shadow-[0_4px_0_var(--mr-accent-pressed)] disabled:opacity-50">
            <Science sx={{ fontSize: 19 }} /> Ativar modo de teste
          </button>
        </div>
      )}

      {active && (
        <div className="mt-5">
          <p className="text-sm font-bold text-(--mr-text-soft)">Encerra automaticamente em {DATE_TIME.format(new Date(testRun.endsAt))}.</p>
          <p className="mt-1 text-xs text-(--mr-text-subtle)">Execução {testRun.id} · {testRun.sessionCount} sessões · {testRun.attemptCount} submissões · {testRun.auditCount} eventos auditados</p>
          <div className="mt-4 flex flex-wrap gap-2">
            <button type="button" onClick={() => navigate('/professor/visao-aluno')} className="inline-flex min-h-10 items-center gap-2 rounded-xl bg-(--mr-info) px-3 text-xs font-black text-(--mr-on-info) shadow-[0_3px_0_var(--mr-info-pressed)]">
              <VisibilityRounded sx={{ fontSize: 18 }} /> Abrir visão do aluno
            </button>
            {ACTIVITIES.map(([phase, label]) => (
              <button key={phase} type="button" onClick={() => navigate(`/professor/teste/${phase}`)} className="min-h-10 rounded-xl border-2 border-(--mr-border) bg-(--mr-surface-muted) px-3 text-xs font-black text-(--mr-info-ink) hover:border-(--mr-info)">
                Iniciar {label}
              </button>
            ))}
            <button type="button" disabled={loading} onClick={() => run(endTeacherTestMode)} className="inline-flex min-h-10 items-center gap-2 rounded-xl border border-red-400/30 px-3 text-xs font-black text-red-300 disabled:opacity-50">
              <StopCircleOutlined sx={{ fontSize: 18 }} /> Encerrar modo de teste
            </button>
          </div>
        </div>
      )}

      {canClean && (
        <div className="mt-5 flex flex-wrap items-center gap-3">
          <p className="text-sm text-(--mr-text-soft)">Execução encerrada: {testRun.sessionCount} sessões, {testRun.attemptCount} submissões e {testRun.auditCount} eventos auditados.</p>
          <button type="button" disabled={loading} onClick={() => run(cleanTeacherTestModeData)} className="inline-flex min-h-10 items-center gap-2 rounded-xl border border-red-400/30 px-3 text-xs font-black text-red-300 disabled:opacity-50">
            <DeleteSweep sx={{ fontSize: 18 }} /> Limpar dados do teste
          </button>
        </div>
      )}

      {error && <p role="alert" className="mt-4 text-sm font-bold text-red-300">{error}</p>}
    </section>
  );
}
