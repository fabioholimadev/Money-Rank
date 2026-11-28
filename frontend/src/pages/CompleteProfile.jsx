import Logout from '@mui/icons-material/Logout';
import VerifiedUserOutlined from '@mui/icons-material/VerifiedUserOutlined';
import { useState } from 'react';
import { useLocation, useNavigate, useSearchParams } from 'react-router-dom';
import ProfileForm from '../components/ProfileForm';
import { useAuth } from '../contexts/AuthContext';
import { getHomePathForProfile } from '../lib/roleAccess';
import { normalizeWorkshopTeamCode } from '../lib/workshopQrCode';
import BrandIdentity from '../components/BrandIdentity';

export default function CompleteProfile() {
  const { aluno, saveProfile, saveWorkshopProfile, logout } = useAuth();
  const location = useLocation();
  const navigate = useNavigate();
  const [searchParams] = useSearchParams();
  const initialTeamCode = normalizeWorkshopTeamCode(searchParams.get('equipe'));
  const [workshopMode, setWorkshopMode] = useState(Boolean(initialTeamCode));
  const destination =
    location.state?.from?.pathname || getHomePathForProfile(aluno);

  const handleSubmit = async (profile) => {
    if (workshopMode) {
      await saveWorkshopProfile(profile);
      navigate('/trilha/oficina', { replace: true });
    } else {
      await saveProfile(profile);
      navigate(destination, { replace: true });
    }
  };

  const handleChangeAccount = async () => {
    await logout();
    navigate('/login', { replace: true });
  };

  return (
    <main className="relative min-h-screen overflow-hidden bg-(--mr-canvas) px-4 py-8 text-(--mr-text) sm:py-12">
      <div className="pointer-events-none absolute -left-28 top-12 h-80 w-80 rounded-full bg-(--mr-accent)/10 blur-3xl" />
      <div className="pointer-events-none absolute -right-24 bottom-12 h-80 w-80 rounded-full bg-(--mr-accent)/5 blur-3xl" />

      <div className="relative mx-auto w-full max-w-3xl">
        <header className="mb-8 text-center">
          <BrandIdentity
            className="mb-5 justify-center"
            markClassName="h-14 w-14"
            nameClassName="text-2xl"
          />
          <p className="text-xs font-black uppercase tracking-[0.25em] text-(--mr-accent-ink)">
            Primeiro Acesso
          </p>
          <h1 className="mt-2 text-3xl font-black tracking-tight sm:text-4xl text-(--mr-text)">
            Complete seu Perfil
          </h1>
          <p className="mx-auto mt-2 max-w-xl text-xs sm:text-sm leading-relaxed text-(--mr-text-muted)">
            {workshopMode
              ? 'Entre na equipe criada pelo professor e acesse somente a trilha Ciência Delas.'
              : 'Personalize sua identidade e conecte sua conta à sua turma para começar na Trilha.'}
          </p>
        </header>

        <section className="rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-6 shadow-2xl backdrop-blur-md sm:p-8">
          <div className="mb-7 flex items-start gap-3 rounded-2xl border border-(--mr-accent)/30 bg-(--mr-accent)/10 p-4">
            <VerifiedUserOutlined
              className="mt-0.5 shrink-0 text-(--mr-accent-ink)"
              sx={{ fontSize: 22 }}
            />
            <div>
              <p className="text-sm font-black text-(--mr-accent-ink)">
                Conta Google Verificada
              </p>
              <p className="mt-0.5 break-all text-xs text-(--mr-text-muted)">
                {aluno?.email}
              </p>
            </div>
          </div>

          {!initialTeamCode && (
            <button
              className="mb-7 w-full rounded-xl border border-(--mr-border-strong) px-4 py-3 text-xs font-black text-(--mr-text-soft) transition hover:border-(--mr-accent) hover:text-(--mr-accent-ink)"
              onClick={() => setWorkshopMode((current) => !current)}
              type="button"
            >
              {workshopMode ? 'Usar cadastro das turmas regulares' : 'Entrar em uma equipe da oficina'}
            </button>
          )}

          <ProfileForm
            initialProfile={aluno}
            initialTeamCode={initialTeamCode}
            onSubmit={handleSubmit}
            submitLabel={workshopMode ? 'Entrar na equipe' : 'Concluir e começar'}
            workshopMode={workshopMode}
          />
        </section>

        <div className="mt-6 text-center">
          <button
            className="inline-flex items-center gap-2 rounded-xl px-4 py-2 text-xs font-bold text-(--mr-text-muted) transition hover:text-rose-400 hover:bg-(--mr-surface) focus:outline-none focus:ring-2 focus:ring-rose-400"
            onClick={handleChangeAccount}
            type="button"
          >
            <Logout sx={{ fontSize: 16 }} />
            Entrar com outra conta
          </button>
        </div>

        <p className="mx-auto mt-4 max-w-xl text-center text-[11px] leading-relaxed text-(--mr-text-subtle)">
          Seu progresso e CapiCoins ficam sincronizados com o Capi Bank com integridade auditável.
        </p>
      </div>
    </main>
  );
}
