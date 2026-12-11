import { fetchApiJson } from '../lib/api';

export async function fetchMyConsent() {
  return fetchApiJson('/api/me/consent');
}

export async function acceptConsent(input) {
  return fetchApiJson('/api/me/consent', { method: 'POST', body: input });
}

export async function revokeConsent() {
  return fetchApiJson('/api/me/consent/revoke', { method: 'POST', body: {} });
}

const ERRORS = {
  consent_confirmation_required: 'Marque as duas confirmações para continuar.',
  invalid_guardian_name: 'Informe o nome completo do responsável.',
  invalid_guardian_relationship: 'Informe o parentesco (ex.: mãe, pai, avó).',
  consent_term_outdated: 'O termo foi atualizado. Recarregue a página e leia a nova versão.',
};

export function consentErrorMessage(error) {
  return ERRORS[error?.payload?.error] || 'Não foi possível registrar agora. Tente novamente.';
}
