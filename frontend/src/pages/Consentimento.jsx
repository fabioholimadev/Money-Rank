import { useEffect, useState } from 'react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import { BrandWordmark } from '../components/BrandIdentity';
import { CONSENT_TERM } from '../constants/consentTerm';
import { markConsentAccepted } from '../lib/consentCache';
import { acceptConsent, consentErrorMessage, fetchMyConsent } from '../services/consentService';

const LABEL = 'mb-2 block text-xs font-black uppercase tracking-widest text-(--mr-text-subtle)';

export default function Consentimento() {
  const navigate = useNavigate();
  const location = useLocation();
  const [status, setStatus] = useState(null);
  const [form, setForm] = useState({ guardianName: '', guardianRelationship: '', guardianConsent: false, studentAssent: false, researchUse: false });
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState('');
  const destination = location.state?.from?.pathname || '/student';

  useEffect(() => {
    let active = true;
    fetchMyConsent().then((result) => { if (active) setStatus(result); }).catch(() => {});
    return () => { active = false; };
  }, []);

  const set = (field) => (event) => setForm((current) => ({
    ...current, [field]: event.target.type === 'checkbox' ? event.target.checked : event.target.value,
  }));

  async function submit(event) {
    event.preventDefault();
    setBusy(true);
    setError('');
    try {
      const result = await acceptConsent({ ...form, termVersion: status?.termVersion });
      setStatus(result);
      markConsentAccepted();
      navigate(destination, { replace: true });
    } catch (acceptError) {
      setError(consentErrorMessage(acceptError));
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="min-h-screen bg-(--mr-canvas) px-4 py-8 text-(--mr-text) sm:py-12">
      <div className="mx-auto max-w-2xl">
        <BrandWordmark className="h-10" />
        <article className="mr-surface mt-6 p-5 sm:p-8">
          <p className="mr-eyebrow">Antes de começar</p>
          <h1 className="mt-2 text-2xl font-black sm:text-3xl">{CONSENT_TERM.title}</h1>
          <p className="mt-3 text-sm leading-6 text-(--mr-text-muted)">{CONSENT_TERM.intro}</p>
          {status?.termVersion && <p className="mt-2 text-xs text-(--mr-text-subtle)">Versão do termo: {status.termVersion}</p>}
          <p className="mt-2 text-xs text-(--mr-text-subtle)">Mais detalhes na <Link to="/privacidade" className="underline">política de privacidade</Link>.</p>

          <div className="mt-6 space-y-4">
            {CONSENT_TERM.sections.map((section) => (
              <section key={section.title}>
                <h2 className="text-base font-black">{section.title}</h2>
                <p className="mt-1 text-sm leading-6 text-(--mr-text-soft)">{section.body}</p>
              </section>
            ))}
          </div>

          {status?.accepted ? (
            <div className="mt-8 border-2 border-(--mr-accent) bg-(--mr-accent-soft) p-4 text-sm font-bold">
              Termo aceito em {new Date(status.record.acceptedAt).toLocaleDateString('pt-BR')} por {status.record.guardianName}.
              <button className="mr-button-primary mt-4 w-full text-sm" type="button" onClick={() => navigate(destination, { replace: true })}>Continuar</button>
            </div>
          ) : (
            <form className="mt-8 space-y-4 border-t-2 border-(--mr-border) pt-6" onSubmit={submit}>
              <div className="grid gap-4 sm:grid-cols-[2fr_1fr]">
                <label className="block"><span className={LABEL}>Nome do responsável</span>
                  <input className="mr-field px-4 text-sm" maxLength={120} minLength={3} required value={form.guardianName} onChange={set('guardianName')} />
                </label>
                <label className="block"><span className={LABEL}>Parentesco</span>
                  <input className="mr-field px-4 text-sm" maxLength={40} minLength={2} placeholder="Mãe, pai, avó…" required value={form.guardianRelationship} onChange={set('guardianRelationship')} />
                </label>
              </div>
              <label className="flex items-start gap-3 text-sm"><input className="mt-1 h-4 w-4 accent-(--mr-accent)" checked={form.guardianConsent} required type="checkbox" onChange={set('guardianConsent')} /> <span><strong>Responsável:</strong> {CONSENT_TERM.guardianStatement}</span></label>
              <label className="flex items-start gap-3 text-sm"><input className="mt-1 h-4 w-4 accent-(--mr-accent)" checked={form.studentAssent} required type="checkbox" onChange={set('studentAssent')} /> <span><strong>Estudante:</strong> {CONSENT_TERM.studentStatement}</span></label>
              <label className="flex items-start gap-3 text-sm"><input className="mt-1 h-4 w-4 accent-(--mr-accent)" checked={form.researchUse} type="checkbox" onChange={set('researchUse')} /> <span>{CONSENT_TERM.researchStatement}</span></label>
              {error && <p className="bg-(--mr-danger-soft) p-3 text-sm font-bold text-(--mr-danger-ink)" role="alert">{error}</p>}
              <button className="mr-button-primary w-full text-sm" disabled={busy} type="submit">{busy ? 'Registrando…' : 'Concordo e quero começar'}</button>
            </form>
          )}
        </article>
      </div>
    </main>
  );
}
