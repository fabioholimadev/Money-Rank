import EmojiEventsRounded from '@mui/icons-material/EmojiEventsRounded';
import GroupsRounded from '@mui/icons-material/GroupsRounded';
import PersonRounded from '@mui/icons-material/PersonRounded';
import { useEffect, useState } from 'react';
import ProfileAvatar from '../components/ProfileAvatar';
import { fetchWorkshopRanking } from '../services/workshopService';

export default function WorkshopRanking() {
  const [data, setData] = useState({ individualRanking: [], teamRanking: [] });
  const [tab, setTab] = useState('teams');
  const [error, setError] = useState('');

  useEffect(() => {
    let active = true;
    fetchWorkshopRanking()
      .then((result) => { if (active) setData(result); })
      .catch((cause) => { if (active) setError(cause.message); });
    const timer = window.setInterval(() => {
      fetchWorkshopRanking().then((result) => { if (active) setData(result); }).catch(() => {});
    }, 15_000);
    return () => { active = false; window.clearInterval(timer); };
  }, []);

  const rows = tab === 'teams' ? data.teamRanking : data.individualRanking;
  return (
    <div className="space-y-6 py-3 text-(--mr-text)">
      <header className="rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-6 sm:p-8">
        <p className="flex items-center gap-2 text-xs font-black uppercase tracking-[0.2em] text-(--mr-warning-ink)"><EmojiEventsRounded /> Competição Ciência Delas</p>
        <h1 className="mt-2 text-3xl font-black text-(--mr-text)">Ranking da oficina</h1>
        <p className="mt-2 text-sm text-(--mr-text-muted)">Cada rodada concluída soma seus pontos em CapiCoins enquanto o período estiver ativo.</p>
      </header>
      <div className="grid grid-cols-2 gap-2 rounded-2xl border border-(--mr-border) bg-(--mr-surface-muted) p-2">
        <button className={`min-h-11 rounded-xl font-black ${tab === 'teams' ? 'bg-(--mr-info) text-(--mr-on-info)' : 'text-(--mr-text-soft)'}`} onClick={() => setTab('teams')} type="button"><GroupsRounded /> Equipes</button>
        <button className={`min-h-11 rounded-xl font-black ${tab === 'individual' ? 'bg-(--mr-info) text-(--mr-on-info)' : 'text-(--mr-text-soft)'}`} onClick={() => setTab('individual')} type="button"><PersonRounded /> Individual</button>
      </div>
      {error && <p className="rounded-xl border border-red-400/30 bg-red-400/10 p-4 text-sm text-red-200">{error}</p>}
      <div className="space-y-3">
        {rows.map((row) => (
          <article className="flex items-center gap-4 rounded-2xl border border-(--mr-border) bg-(--mr-surface) p-4" key={row.teamId || row.studentUid}>
            <span className="w-10 text-center text-xl font-black text-(--mr-warning-ink)">{row.position}º</span>
            {tab === 'individual' && <ProfileAvatar avatarId={String(row.avatarId || '').toLowerCase().replaceAll('_', '-')} photoUrl={row.avatarUrl} name={row.preferredName} size="sm" />}
            <div className="min-w-0 flex-1">
              <p className="truncate font-black text-(--mr-text)">{tab === 'teams' ? row.teamName : row.preferredName}</p>
              <p className="text-xs text-(--mr-text-muted)">{tab === 'teams' ? `${row.memberCount} participante(s)` : row.teamName}</p>
            </div>
            <strong className="text-lg text-(--mr-accent-ink)">{row.capiCoins} CapiCoins</strong>
          </article>
        ))}
        {!error && rows.length === 0 && <p className="rounded-2xl border border-dashed border-(--mr-border-strong) p-8 text-center text-sm text-(--mr-text-muted)">O ranking aparecerá assim que as equipes começarem a pontuar.</p>}
      </div>
    </div>
  );
}
