// Dados do aluno pela API do Money Rank. O navegador não acessa mais o SQL
// Connect diretamente (fase 6 da migração para Django).
import {
  mapDataConnectUser,
  toDataConnectAvatar,
  toDataConnectClass,
} from '../lib/profileDataMapper';
import { fetchApiJson } from '../lib/api';

const MIN_PHASE = 1;
const MAX_PHASE = 4;

function normalizePhaseNumber(phaseNumber) {
  const normalizedPhase = Number(phaseNumber);

  if (
    !Number.isInteger(normalizedPhase) ||
    normalizedPhase < MIN_PHASE ||
    normalizedPhase > MAX_PHASE
  ) {
    throw new Error('A fase informada não existe na trilha atual.');
  }

  return normalizedPhase;
}

function isHttpsUrl(value) {
  if (typeof value !== 'string') {
    return false;
  }

  try {
    return new URL(value).protocol === 'https:';
  } catch {
    return false;
  }
}

export async function fetchMyStudentProfile() {
  const result = await fetchApiJson('/api/me/profile');
  return mapDataConnectUser(result.profile);
}

export async function syncStudentProfile(profile) {
  const classGroup = toDataConnectClass(profile.turma);
  if (!classGroup) {
    throw new Error('A turma informada não é válida.');
  }

  const body = {
    preferredName: profile.nome,
    classGroup,
  };
  const avatarId = toDataConnectAvatar(profile.avatar_id);

  if (profile.avatar_id && !avatarId) {
    throw new Error('A Capi escolhida não é válida.');
  }

  if (avatarId) {
    body.avatarId = avatarId;
  } else if (isHttpsUrl(profile.avatar_url)) {
    body.avatarUrl = profile.avatar_url;
  }
  const result = await fetchApiJson('/api/me/profile', {
    method: 'PUT',
    body,
  });
  return mapDataConnectUser(result.profile);
}

export async function fetchMyProgress() {
  const result = await fetchApiJson('/api/me/progress');
  return result.progress ?? [];
}

export async function fetchMyCapiCoinTransactions(offset = 0) {
  const safeOffset = Number.isInteger(offset) && offset >= 0 ? offset : 0;
  const result = await fetchApiJson(`/api/me/transactions?offset=${safeOffset}`);
  return result.transactions ?? [];
}

/**
 * Corrige somente perfis antigos que ainda estavam na Fase 1 sem qualquer
 * progresso. A operação do servidor impede que um aluno já iniciado seja
 * reiniciado.
 */
export async function initializeLegacyTrail() {
  const result = await fetchApiJson('/api/me/trail/initialize', { method: 'POST' });
  return result.saved === true;
}

export async function completeIntroductionStep() {
  const result = await fetchApiJson('/api/me/trail/introduction/complete', {
    method: 'POST',
  });
  if (!result.saved) {
    throw new Error(
      'O Passo 0 já foi concluído ou não é a etapa atual do aluno.',
    );
  }
  const transaction = result.transaction;

  return {
    reward: Number(transaction?.amount ?? 0),
    baseReward: Number(transaction?.baseAmount ?? 0),
    multiplierPercent: Number(
      transaction?.streakMultiplierPercent ?? 100,
    ),
    streakBonus: Number(transaction?.streakBonus ?? 0),
  };
}

export async function completePhaseContent(phaseNumber) {
  const normalizedPhase = normalizePhaseNumber(phaseNumber);
  const result = await fetchApiJson('/api/me/trail/content/complete', {
    method: 'POST',
    body: { phaseNumber: normalizedPhase },
  });
  const saved = result.saved === true;
  const transaction = result.transaction;

  return {
    saved,
    reward: Number(transaction?.amount ?? 0),
    baseReward: Number(transaction?.baseAmount ?? 0),
    multiplierPercent: Number(
      transaction?.streakMultiplierPercent ?? 100,
    ),
    streakBonus: Number(transaction?.streakBonus ?? 0),
  };
}
