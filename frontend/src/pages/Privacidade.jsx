import { Link } from 'react-router-dom';
import { BrandWordmark } from '../components/BrandIdentity';
import { PRIVACY_POLICY } from '../constants/privacyPolicy';

export default function Privacidade() {
  return (
    <main className="min-h-screen bg-(--mr-canvas) px-4 py-8 text-(--mr-text) sm:py-12">
      <div className="mx-auto max-w-2xl">
        <Link to="/" aria-label="Voltar à página inicial"><BrandWordmark className="h-10" /></Link>
        <article className="mr-surface mt-6 p-5 sm:p-8">
          <p className="mr-eyebrow">LGPD</p>
          <h1 className="mt-2 text-2xl font-black sm:text-3xl">{PRIVACY_POLICY.title}</h1>
          <p className="mt-2 text-xs text-(--mr-text-subtle)">
            Atualizada em {PRIVACY_POLICY.updatedAt}
            {PRIVACY_POLICY.draft && ' · versão provisória, em validação com a escola'}
          </p>
          <p className="mt-4 text-sm leading-6 text-(--mr-text-muted)">{PRIVACY_POLICY.intro}</p>
          <div className="mt-6 space-y-4">
            {PRIVACY_POLICY.sections.map((section) => (
              <section key={section.title}>
                <h2 className="text-base font-black">{section.title}</h2>
                <p className="mt-1 text-sm leading-6 text-(--mr-text-soft)">{section.body}</p>
              </section>
            ))}
          </div>
          <div className="mt-8 flex flex-wrap gap-3 border-t-2 border-(--mr-border) pt-6">
            <Link to="/" className="mr-button-secondary text-sm">Página inicial</Link>
            <Link to="/login" className="mr-button-primary text-sm">Entrar na plataforma</Link>
          </div>
        </article>
      </div>
    </main>
  );
}
