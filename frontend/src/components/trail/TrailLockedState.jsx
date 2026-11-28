import ArrowBack from '@mui/icons-material/ArrowBack';
import Lock from '@mui/icons-material/Lock';
import { useNavigate } from 'react-router-dom';

import TrailPageShell from './TrailPageShell';

export default function TrailLockedState({
  title = 'Etapa bloqueada',
  message = 'Conclua a etapa anterior para continuar sua jornada.',
}) {
  const navigate = useNavigate();

  return (
    <TrailPageShell>
      <section className="rounded-3xl border border-(--mr-border) bg-(--mr-surface-muted) p-8 text-center text-(--mr-text)">
        <div className="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-2xl bg-(--mr-surface) text-(--mr-text-subtle)">
          <Lock sx={{ fontSize: 28 }} aria-hidden="true" />
        </div>
        <h1 className="text-2xl font-black">{title}</h1>
        <p className="mx-auto mt-3 max-w-md text-sm leading-relaxed text-(--mr-text-muted)">
          {message}
        </p>
        <button
          type="button"
          onClick={() => navigate('/trilha')}
          className="mx-auto mt-6 flex items-center gap-2 rounded-xl bg-(--mr-accent) px-5 py-3 text-sm font-black text-(--mr-on-accent) transition-colors hover:bg-(--mr-accent-bright)"
        >
          <ArrowBack sx={{ fontSize: 18 }} aria-hidden="true" />
          Voltar ao mapa
        </button>
      </section>
    </TrailPageShell>
  );
}
