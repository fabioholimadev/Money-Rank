import { useEffect, useState } from 'react';
import { Navigate, Outlet, useLocation } from 'react-router-dom';
import { fetchMyConsent } from '../services/consentService';
import { isConsentAccepted, markConsentAccepted } from '../lib/consentCache';

// Só bloqueia quando a API diz que o termo é obrigatório (CONSENT_REQUIRED) e
// ainda não foi aceito. Se a consulta falhar, deixa passar: o termo não pode
// derrubar a trilha por um erro de rede.
export default function ConsentGate() {
  const location = useLocation();
  const [state, setState] = useState(isConsentAccepted() ? 'ok' : 'loading');

  useEffect(() => {
    if (isConsentAccepted()) return undefined;
    let active = true;
    fetchMyConsent()
      .then((status) => {
        if (!active) return;
        const ok = !status.required || status.accepted;
        if (ok) markConsentAccepted();
        setState(ok ? 'ok' : 'needed');
      })
      .catch(() => { if (active) setState('ok'); });
    return () => { active = false; };
  }, []);

  if (state === 'loading') {
    return (
      <div className="flex min-h-64 items-center justify-center" role="status">
        <span className="h-10 w-10 animate-spin rounded-full border-4 border-(--mr-border) border-t-(--mr-accent)" aria-label="Carregando" />
      </div>
    );
  }
  if (state === 'needed') return <Navigate replace state={{ from: location }} to="/consentimento" />;
  return <Outlet />;
}
