import { fetchApiJson } from '../lib/api';

// --- Escola (admin ou professor da escola) ---------------------------------

export async function fetchSchoolClasses(schoolId, { includeInactive = false } = {}) {
  const path = `/api/schools/${encodeURIComponent(schoolId)}/classes`;
  const result = await fetchApiJson(includeInactive ? `${path}?includeInactive=true` : path);
  return result.classes || [];
}

export async function createSchoolClass(schoolId, input) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/classes`, { method: 'POST', body: input });
  return result.class;
}

export async function updateSchoolClass(schoolId, classId, input) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/classes/${encodeURIComponent(classId)}`, { method: 'PUT', body: input });
  return result.class;
}

export async function fetchSchoolSeasons(schoolId) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons`);
  return { seasons: result.seasons || [], currentSeasonId: result.currentSeasonId || null };
}

export async function createSchoolSeason(schoolId, input) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons`, { method: 'POST', body: input });
  return result.season;
}

export async function deleteSchoolSeason(schoolId, seasonId) {
  return fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons/${encodeURIComponent(seasonId)}`, { method: 'DELETE' });
}

export async function setSchoolSeasonStatus(schoolId, seasonId, status) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons/${encodeURIComponent(seasonId)}/status`, { method: 'POST', body: { status } });
  return result.season;
}

export async function createNextSchoolSeason(schoolId, seasonId) {
  const result = await fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons/${encodeURIComponent(seasonId)}/next`, { method: 'POST', body: {} });
  return result.season;
}

export async function fetchSchoolSeasonRanking(schoolId, seasonId) {
  return fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/seasons/${encodeURIComponent(seasonId)}/ranking`);
}

// --- Aluno ------------------------------------------------------------------

export async function fetchMySchool() {
  return fetchApiJson('/api/me/school');
}

export async function joinMyClass(classId) {
  return fetchApiJson('/api/me/school', { method: 'PUT', body: { classId } });
}

export async function fetchMySchoolRanking() {
  return fetchApiJson('/api/me/school-ranking');
}

// --- Textos -----------------------------------------------------------------

export const CADENCE_LABELS = {
  WEEKLY: 'Semanal',
  MONTHLY: 'Mensal',
  QUARTERLY: 'Trimestral',
  CUSTOM: 'Período livre',
};

export const SCORING_LABELS = {
  TOTAL: 'Soma dos pontos da turma',
  AVERAGE: 'Média por aluno',
};

export const SEASON_STATUS = {
  DRAFT: 'Rascunho',
  ACTIVE: 'Ativa',
  CLOSED: 'Encerrada',
};

const ERROR_MESSAGES = {
  invalid_class_name: 'O nome da turma precisa ter de 2 a 60 caracteres.',
  class_name_in_use: 'Já existe uma turma com esse nome nesta escola.',
  class_not_found: 'Turma não encontrada. Atualize a página.',
  invalid_season_start: 'Informe a data de início.',
  invalid_season_end: 'Informe a data de fim.',
  invalid_prizes: 'Cada prêmio precisa de posição e descrição (2 a 160 caracteres).',
  season_overlap: 'Já existe uma temporada ativa nesse intervalo. Encerre a atual antes.',
  season_closed: 'Uma temporada encerrada não pode ser alterada.',
  season_already_started: 'A temporada já começou e não pode mais ser alterada.',
  school_required: 'Sua conta ainda não está vinculada a uma escola.',
  school_staff_required: 'Você não tem permissão para administrar esta escola.',
  season_end_required: 'No período livre, informe também a data de fim.',
  season_window_too_long: 'O período livre pode ter no máximo 200 dias.',
  invalid_season_window: 'A data de fim precisa ser depois do início.',
  season_not_draft: 'Só dá para apagar temporadas em rascunho.',
  student_profile_required: 'Complete o seu perfil antes de escolher a turma.',
};

export function schoolErrorMessage(error, fallback = 'Não foi possível concluir. Tente novamente.') {
  const code = error?.payload?.error;
  return ERROR_MESSAGES[code] || error?.payload?.message || fallback;
}
