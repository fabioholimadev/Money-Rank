import assert from 'node:assert/strict';
import test from 'node:test';
import {
  buildAdminTree,
  normalizeEmail,
  normalizeOptionalSchoolId,
  normalizeSchoolInput,
  normalizeStandaloneWorkshopInput,
  normalizeTeacherAssignment,
} from '../admin.mjs';

const SCHOOL_ID = '11111111-1111-4111-8111-111111111111';

test('valida escola com nome, cidade e UF', () => {
  assert.deepEqual(normalizeSchoolInput({ name: '  EEEP   Exemplo ', city: 'Fortaleza', state: 'ce' }), {
    name: 'EEEP Exemplo', city: 'Fortaleza', state: 'CE',
  });
  assert.throws(() => normalizeSchoolInput({ name: 'ab' }), /invalid_school_name/);
  assert.throws(() => normalizeSchoolInput({ name: 'Escola', state: 'XX' }), /invalid_school_state/);
  assert.equal(normalizeSchoolInput({ name: 'Escola', active: false }, { requireActive: true }).active, false);
});

test('normaliza e-mail e vínculo de professor', () => {
  assert.equal(normalizeEmail(' Prof@Escola.CE.gov.br '), 'prof@escola.ce.gov.br');
  assert.throws(() => normalizeEmail('sem-arroba'), /invalid_email/);
  assert.deepEqual(normalizeTeacherAssignment({ email: 'a@b.co', schoolId: SCHOOL_ID }), { email: 'a@b.co', schoolId: SCHOOL_ID });
  assert.throws(() => normalizeTeacherAssignment({ email: 'a@b.co', schoolId: 'x' }), /invalid_school_id/);
  assert.equal(normalizeOptionalSchoolId(''), null);
  assert.equal(normalizeOptionalSchoolId(SCHOOL_ID), SCHOOL_ID);
});

test('oficina independente começa agora ou fica agendada', () => {
  const now = new Date('2026-11-28T12:00:00.000Z');
  const immediate = normalizeStandaloneWorkshopInput({ name: 'Oficina', startNow: true, endsAt: '2026-11-28T15:00:00.000Z' }, now);
  assert.equal(immediate.status, 'ACTIVE');
  assert.ok(Date.parse(immediate.startsAt) < now.getTime());

  const scheduled = normalizeStandaloneWorkshopInput({ name: 'Oficina', startNow: false, startsAt: '2026-11-29T12:00:00.000Z', endsAt: '2026-11-29T15:00:00.000Z' }, now);
  assert.equal(scheduled.status, 'SCHEDULED');

  assert.throws(() => normalizeStandaloneWorkshopInput({ name: 'Oficina', endsAt: '2026-11-28T11:00:00.000Z' }, now), /invalid_workshop_window|workshop_window_in_past/);
  assert.throws(() => normalizeStandaloneWorkshopInput({ name: 'Oficina', endsAt: '2027-11-28T11:00:00.000Z' }, now), /workshop_window_too_long/);
});

test('monta a árvore escola → professor → dependentes', () => {
  const tree = buildAdminTree({
    schools: [{ id: SCHOOL_ID, name: 'Escola A', active: true, workshopCount: 1 }],
    users: [
      { uid: 't1', role: 'TEACHER', preferredName: 'Prof', email: 'p@e.br', schoolId: SCHOOL_ID },
      { uid: 't2', role: 'TEACHER', preferredName: 'Sem escola', email: 's@e.br', schoolId: null },
      { uid: 's1', role: 'STUDENT', preferredName: 'Ana', schoolId: SCHOOL_ID, workshopTeacherUid: 't1', workshopName: 'Oficina' },
      { uid: 's2', role: 'STUDENT', preferredName: 'Bia', schoolId: SCHOOL_ID },
      { uid: 's3', role: 'STUDENT', preferredName: 'Caio', schoolId: null },
    ],
    invites: [{ id: 'i1', email: 'novo@e.br', schoolId: SCHOOL_ID, acceptedAt: null }],
    workshops: [{ id: 'w1', name: 'Oficina', createdByUid: 't1', schoolId: SCHOOL_ID }],
  });

  const [school] = tree.schools;
  assert.equal(school.teachers.length, 1);
  assert.deepEqual(school.teachers[0].dependents.map((student) => student.uid), ['s1']);
  assert.deepEqual(school.unassignedStudents.map((student) => student.uid), ['s2']);
  assert.equal(school.pendingInvites.length, 1);
  assert.deepEqual(tree.teachersWithoutSchool.map((teacher) => teacher.uid), ['t2']);
  assert.deepEqual(tree.studentsWithoutSchool.map((student) => student.uid), ['s3']);
  assert.equal(tree.totals.students, 3);
  assert.equal(tree.totals.pendingInvites, 1);
});
