import { useCallback, useState } from 'react';
import Check from '@mui/icons-material/Check';
import EmailOutlined from '@mui/icons-material/EmailOutlined';
import GroupsOutlined from '@mui/icons-material/GroupsOutlined';
import MonetizationOn from '@mui/icons-material/MonetizationOn';
import ProfileAvatar from '../components/ProfileAvatar';
import ProfileForm from '../components/ProfileForm';
import { useAuth } from '../contexts/AuthContext';

function InfoCard({ icon, label, value, accent = 'text-(--mr-text)' }) {
  return (
    <div className="rounded-3xl border border-(--mr-border) bg-(--mr-surface-muted) p-5 shadow-sm transition-all hover:border-(--mr-accent)/30 hover:shadow-md">
      <div className="mb-3 flex items-center gap-2">
        <span className="text-(--mr-accent-ink)">{icon}</span>
        <span className="text-xs font-black uppercase tracking-wider text-(--mr-text-muted)">
          {label}
        </span>
      </div>
      <p className={`truncate text-base font-black ${accent}`}>{value}</p>
    </div>
  );
}

export default function Perfil() {
  const { aluno, saveProfile, loading } = useAuth();
  const [successMessage, setSuccessMessage] = useState('');

  const handleSave = useCallback(
    async (profile) => {
      await saveProfile(profile);
      setSuccessMessage('Perfil atualizado com sucesso.');
    },
    [saveProfile]
  );

  if (loading || !aluno) {
    return (
      <div className="flex min-h-[60vh] items-center justify-center">
        <div
          aria-label="Carregando perfil"
          className="h-10 w-10 animate-spin rounded-full border-4 border-(--mr-accent) border-t-transparent"
          role="status"
        />
      </div>
    );
  }

  return (
    <div className="relative flex flex-col gap-8 text-(--mr-text)">
      <div
        className="pointer-events-none fixed inset-0 opacity-[0.02]"
        style={{
          backgroundImage:
            'radial-gradient(var(--mr-accent) 1px, transparent 1px)',
          backgroundSize: '32px 32px',
        }}
      />

      <header className="relative">
        <span className="text-xs font-black uppercase tracking-[0.25em] text-(--mr-accent-ink)">
          Meu Perfil
        </span>
        <h1 className="mt-1 text-3xl sm:text-4xl font-black tracking-tight text-(--mr-text)">
          Configurações da Conta
        </h1>
      </header>

      {/* ── CARD PRINCIPAL DE IDENTIFICAÇÃO ─────────────────────────── */}
      <section className="relative flex flex-col items-start gap-5 rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-5 shadow-xl sm:flex-row sm:items-center sm:p-7">
        <div className="relative">
          <ProfileAvatar
            avatarId={aluno.avatar_id}
            className="border-2 border-(--mr-accent) shadow-[0_0_20px_rgba(93,214,44,0.25)]"
            name={aluno.nome}
            photoUrl={aluno.avatar_url}
            size="lg"
          />
        </div>
        <div className="min-w-0">
          <p className="truncate text-xl sm:text-2xl font-black tracking-tight text-(--mr-text)">
            {aluno.nome}
          </p>
          <div className="mt-1 flex items-center gap-2">
            <span className="px-2.5 py-0.5 rounded-full text-[10px] font-black uppercase tracking-wider bg-(--mr-accent)/10 border border-(--mr-accent)/30 text-(--mr-accent-ink)">
              {aluno.turma || '3º DSA'}
            </span>
            <span className="text-xs text-(--mr-text-subtle)">•</span>
            <span className="text-xs font-bold text-(--mr-text-muted)">
              {aluno.is_admin ? 'Professor / Orientador' : 'Estudante'}
            </span>
          </div>
        </div>
      </section>

      {/* ── INFORMAÇÕES DA CONTA ────────────────────────────────────── */}
      <section className="relative">
        <h2 className="mb-4 text-xs font-black uppercase tracking-[0.25em] text-(--mr-text-muted)">
          Dados Cadastrais
        </h2>
        <div className="grid grid-cols-1 gap-4 sm:grid-cols-3">
          <InfoCard
            icon={<EmailOutlined sx={{ fontSize: 20 }} />}
            label="E-mail Google"
            value={aluno.email}
          />
          <InfoCard
            accent="text-(--mr-accent-ink)"
            icon={<MonetizationOn sx={{ fontSize: 20 }} />}
            label="Saldo em Carteira"
            value={`${(aluno.capicoins ?? 0).toLocaleString('pt-BR')} CapiCoins`}
          />
          <InfoCard
            icon={<GroupsOutlined sx={{ fontSize: 20 }} />}
            label="Turma Atual"
            value={aluno.turma || 'Não definida'}
          />
        </div>
      </section>

      {/* ── FORMULÁRIO DE EDIÇÃO ────────────────────────────────────── */}
      <section className="relative rounded-3xl border border-(--mr-border) bg-(--mr-surface) p-6 sm:p-8 shadow-xl">
        <div className="mb-6">
          <h2 className="text-sm font-black uppercase tracking-[0.2em] text-(--mr-accent-ink)">
            Alterar Dados
          </h2>
          <p className="mt-1 text-xs sm:text-sm text-(--mr-text-muted)">
            Atualize seu nome preferido, turma escolar ou selecione um novo avatar profissional.
          </p>
        </div>

        {successMessage && (
          <div
            className="mb-5 flex items-center gap-2 rounded-2xl border border-(--mr-accent)/40 bg-(--mr-accent)/10 px-4 py-3 text-sm font-bold text-(--mr-accent-ink)"
            role="status"
          >
            <Check sx={{ fontSize: 20 }} />
            {successMessage}
          </div>
        )}

        <ProfileForm
          initialProfile={aluno}
          onSubmit={handleSave}
          requireChanges
          submitLabel="Salvar alterações"
        />
      </section>

      {/* ── AUDITORIA CAPI BANK ─────────────────────────────────────── */}
      <section className="relative rounded-3xl border border-(--mr-accent)/20 bg-(--mr-surface) p-6 shadow-sm">
        <p className="text-xs sm:text-sm leading-relaxed text-(--mr-text-muted)">
          Seu perfil e seu histórico de transações são auditados pelo{' '}
          <strong className="text-(--mr-text)">Capi Bank</strong> com integridade transacional garantida para a competição.
        </p>
      </section>
    </div>
  );
}
