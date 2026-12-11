import { fetchApiJson } from '../lib/api';

export async function fetchSchoolAnalytics(schoolId, { days = 30, classId = '' } = {}) {
  const query = new URLSearchParams({ days: String(days) });
  if (classId) query.set('classId', classId);
  return fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/analytics?${query}`);
}

export async function fetchSchoolStudents(schoolId) {
  return fetchApiJson(`/api/schools/${encodeURIComponent(schoolId)}/students`);
}
