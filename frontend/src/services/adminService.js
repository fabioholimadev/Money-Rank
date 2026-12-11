import { fetchApiJson } from '../lib/api';

export async function fetchAdminOverview() {
  return fetchApiJson('/api/admin/overview');
}

export async function createSchool(input) {
  const result = await fetchApiJson('/api/admin/schools', { method: 'POST', body: input });
  return result.school;
}

export async function updateSchool(schoolId, input) {
  const result = await fetchApiJson(`/api/admin/schools/${schoolId}`, { method: 'PUT', body: input });
  return result.school;
}

export async function assignTeacher({ email, schoolId }) {
  return fetchApiJson('/api/admin/teachers', { method: 'POST', body: { email, schoolId } });
}

export async function revokeTeacher(uid) {
  return fetchApiJson(`/api/admin/teachers/${encodeURIComponent(uid)}`, { method: 'DELETE' });
}

export async function deleteInvite(inviteId) {
  return fetchApiJson(`/api/admin/invites/${inviteId}`, { method: 'DELETE' });
}

export async function setUserSchool(uid, schoolId) {
  return fetchApiJson(`/api/admin/users/${encodeURIComponent(uid)}/school`, {
    method: 'PUT',
    body: { schoolId: schoolId || null },
  });
}
