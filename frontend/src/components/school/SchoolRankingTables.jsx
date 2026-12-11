/* eslint-disable react-refresh/only-export-components */
import MonetizationOn from '@mui/icons-material/MonetizationOn';
import { CADENCE_LABELS, SCORING_LABELS } from '../../services/schoolRankingService';

const DATE = new Intl.DateTimeFormat('pt-BR', { timeZone: 'America/Fortaleza', day: '2-digit', month: '2-digit', year: 'numeric' });

export function formatSeasonDate(value) {
  return value ? DATE.format(new Date(value)) : '—';
}

// O fim da temporada é exclusivo (meia-noite do dia seguinte): mostra o último dia.
export function formatSeasonRange(season) {
  if (!season) return '';
  const end = season.endsAt ? new Date(new Date(season.endsAt).getTime() - 1000) : null;
  return `${formatSeasonDate(season.startsAt)} a ${end ? DATE.format(end) : '—'}`;
}

export function seasonSubtitle(season) {
  if (!season) return '';
  return `${CADENCE_LABELS[season.cadence] || season.cadence} · ${formatSeasonRange(season)} · ${SCORING_LABELS[season.classScoring] || ''}`;
}

function medal(position) {
  return { 1: '🥇', 2: '🥈', 3: '🥉' }[position] || `${position}º`;
}

function points(value) {
  return Number(value || 0).toLocaleString('pt-BR', { maximumFractionDigits: 1 });
}

export function PrizeList({ prizes = [] }) {
  if (!prizes.length) return null;
  return (
    <ul className="mt-3 flex flex-wrap gap-2 text-xs">
      {prizes.map((prize) => (
        <li key={`${prize.target}-${prize.position}`} className="border-2 border-(--mr-border) bg-(--mr-surface-muted) px-3 py-1.5 font-bold text-(--mr-text-soft)">
          🏆 {prize.position}º {prize.target === 'CLASS' ? 'turma' : 'aluno'}: {prize.description}
        </li>
      ))}
    </ul>
  );
}

export function ClassRankingTable({ rows = [], scoring = 'TOTAL', highlightClassId = null }) {
  if (!rows.length) return <p className="p-6 text-center text-sm text-(--mr-text-muted)">Nenhuma turma ativa ainda.</p>;
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-left text-sm">
        <thead className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
          <tr>
            <th className="w-16 px-4 py-3">Pos.</th>
            <th className="px-4 py-3">Turma</th>
            <th className="px-4 py-3 text-center">Participação</th>
            <th className="px-4 py-3 text-right">{scoring === 'AVERAGE' ? 'Média' : 'Pontos'}</th>
          </tr>
        </thead>
        <tbody>
          {rows.map((row) => (
            <tr key={row.classId} className={`border-b border-(--mr-border)/60 last:border-0 ${row.classId === highlightClassId ? 'bg-(--mr-accent-soft)' : ''}`}>
              <td className="px-4 py-3 font-black">{medal(row.position)}</td>
              <td className="px-4 py-3 font-black text-(--mr-text)">{row.className}</td>
              <td className="px-4 py-3 text-center text-xs font-bold text-(--mr-text-soft)">{row.participatingStudents}/{row.registeredStudents}</td>
              <td className="px-4 py-3 text-right font-black text-(--mr-accent-ink) tabular-nums">{points(row.score ?? row.totalPoints)}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export function StudentRankingTable({ rows = [], limit = 50, me = null }) {
  if (!rows.length) return <p className="p-6 text-center text-sm text-(--mr-text-muted)">Ninguém pontuou nesta temporada ainda.</p>;
  return (
    <div className="overflow-x-auto">
      <table className="w-full text-left text-sm">
        <thead className="border-b border-(--mr-border) text-xs uppercase tracking-wider text-(--mr-text-subtle)">
          <tr>
            <th className="w-16 px-4 py-3">Pos.</th>
            <th className="px-4 py-3">Aluno</th>
            <th className="px-4 py-3 text-right">Pontos</th>
          </tr>
        </thead>
        <tbody>
          {rows.slice(0, limit).map((row, index) => {
            const isMe = me && row.position === me.position && row.preferredName === me.preferredName;
            return (
              <tr key={row.uid || `${row.position}-${row.preferredName}-${index}`} className={`border-b border-(--mr-border)/60 last:border-0 ${isMe ? 'bg-(--mr-accent-soft)' : ''}`}>
                <td className="px-4 py-3 font-black">{medal(row.position)}</td>
                <td className="px-4 py-3">
                  <p className="font-black text-(--mr-text)">{row.preferredName}{isMe && <span className="ml-2 text-xs text-(--mr-accent-ink)">você</span>}</p>
                  {row.className && <p className="text-[11px] font-bold uppercase tracking-wider text-(--mr-text-muted)">{row.className}</p>}
                </td>
                <td className="px-4 py-3 text-right">
                  <span className="inline-flex items-center gap-1 font-black text-(--mr-accent-ink) tabular-nums"><MonetizationOn sx={{ fontSize: 16 }} />{points(row.totalPoints)}</span>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </div>
  );
}
