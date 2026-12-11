import { useEffect, useState } from 'react';
import { Surface } from '../ui/DesignSystem';
import { ClassRankingTable, PrizeList, StudentRankingTable, seasonSubtitle } from './SchoolRankingTables';
import { fetchMySchool, fetchMySchoolRanking, joinMyClass, schoolErrorMessage } from '../../services/schoolRankingService';

// Ranking da escola do aluno: escolha da turma e a temporada em vigor.
// Alunos sem escola vinculada não veem nada (continua só o ranking geral).
export default function MySchoolRanking() {
  const [school, setSchool] = useState(null);
  const [ranking, setRanking] = useState(null);
  const [selectedClass, setSelectedClass] = useState('');
  const [tab, setTab] = useState('classes');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');

  const [revision, setRevision] = useState(0);

  useEffect(() => {
    let active = true;
    fetchMySchool()
      .then(async (mine) => {
        const next = mine?.school ? await fetchMySchoolRanking() : null;
        if (active) { setSchool(mine); setRanking(next); }
      })
      .catch((loadError) => {
        if (active && loadError?.status !== 404) setError(schoolErrorMessage(loadError, 'Não foi possível carregar o ranking da escola.'));
      });
    return () => { active = false; };
  }, [revision]);

  if (!school?.school && !error) return null;

  async function join() {
    if (!selectedClass) return;
    setBusy(true);
    setError('');
    try {
      await joinMyClass(selectedClass);
      setRevision((value) => value + 1);
    } catch (joinError) {
      setError(schoolErrorMessage(joinError));
    } finally {
      setBusy(false);
    }
  }

  const season = ranking?.season;
  const me = ranking?.me;

  return (
    <Surface className="p-5 sm:p-6">
      <div className="flex flex-col justify-between gap-4 md:flex-row md:items-start">
        <div>
          <p className="mr-eyebrow">Ranking da escola</p>
          <h2 className="mt-1 text-2xl font-black text-(--mr-text)">{season ? season.name : school?.school?.name || 'Sua escola'}</h2>
          {season && <p className="mt-1 text-xs text-(--mr-text-muted)">{seasonSubtitle(season)}</p>}
        </div>
        {me && (
          <div className="border-2 border-(--mr-accent) bg-(--mr-accent-soft) px-4 py-3 text-center">
            <p className="text-xs font-black uppercase tracking-wider text-(--mr-accent-ink)">Sua posição</p>
            {Number(me.totalPoints) > 0 ? (
              <>
                <p className="mr-pixel-font text-3xl text-(--mr-text)">{me.position}º</p>
                <p className="text-xs font-bold text-(--mr-text-soft)">{Number(me.totalPoints).toLocaleString('pt-BR')} pontos</p>
              </>
            ) : (
              <p className="mt-1 max-w-40 text-xs font-bold text-(--mr-text-soft)">Faça uma atividade da trilha para entrar no ranking.</p>
            )}
          </div>
        )}
      </div>

      {error && <p role="alert" className="mt-4 bg-(--mr-danger-soft) p-3 text-sm font-bold text-(--mr-danger-ink)">{error}</p>}

      {school?.school && !school.classId && (
        <div className="mt-5 border-2 border-dashed border-(--mr-border) p-4">
          <p className="text-sm font-bold">Escolha a sua turma para pontuar por ela no ranking da escola.</p>
          {school.classes?.length ? (
            <div className="mt-3 flex flex-wrap gap-2">
              <select aria-label="Sua turma" className="mr-field max-w-xs px-3 text-sm" value={selectedClass} onChange={(event) => setSelectedClass(event.target.value)}>
                <option value="">Selecione…</option>
                {school.classes.map((row) => <option key={row.id} value={row.id}>{row.name}{row.shift ? ` · ${row.shift}` : ''}</option>)}
              </select>
              <button className="mr-button-primary text-sm" disabled={!selectedClass || busy} type="button" onClick={join}>Confirmar turma</button>
            </div>
          ) : (
            <p className="mt-2 text-sm text-(--mr-text-muted)">A escola ainda não cadastrou as turmas.</p>
          )}
        </div>
      )}

      {school?.school && !season && (
        <p className="mt-5 text-sm text-(--mr-text-muted)">
          Nenhuma temporada aberta agora.{ranking?.lastSeason ? ` A última foi "${ranking.lastSeason.name}".` : ' Quando a escola abrir uma, ela aparece aqui.'}
        </p>
      )}

      {season && (
        <>
          <PrizeList prizes={season.prizes} />
          <div className="mt-5 flex gap-2" role="tablist">
            {[['classes', 'Turmas'], ['students', 'Alunos']].map(([value, label]) => (
              <button key={value} aria-selected={tab === value} role="tab" type="button" onClick={() => setTab(value)}
                className={`min-h-10 border-2 px-4 text-sm font-black ${tab === value ? 'border-(--mr-accent) bg-(--mr-accent) text-(--mr-on-accent)' : 'border-(--mr-border) text-(--mr-text-muted)'}`}>
                {label}
              </button>
            ))}
          </div>
          <div className="mt-3 border-2 border-(--mr-border)">
            {tab === 'classes'
              ? <ClassRankingTable rows={ranking.classRanking} scoring={season.classScoring} highlightClassId={school?.classId} />
              : <StudentRankingTable rows={ranking.individualRanking} me={me} />}
          </div>
        </>
      )}
    </Surface>
  );
}
