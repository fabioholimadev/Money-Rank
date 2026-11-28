// Teste ponta a ponta contra o SQL Connect Emulator (nunca contra produção).
// Cobre: admin cria escola, promove professor, convida outro; professor cria
// oficina independente e equipe; aluno entra pela equipe e vira dependente;
// convidado recebe o papel ao completar o perfil; período regular pode
// coincidir com a oficina.
//
// Uso (com o emulador ativo em 127.0.0.1:9399 ou no Docker):
//   node scripts/test-admin-workshop-flow.mjs
import assert from 'node:assert/strict';
import crypto from 'node:crypto';

const emulatorHost = process.env.DATA_CONNECT_EMULATOR_HOST || '127.0.0.1:9399';
if (!/^(127\.0\.0\.1|localhost|dataconnect)(:\d+)?$/.test(emulatorHost)) {
  throw new Error('Este teste só roda contra o emulador local.');
}

const run = crypto.randomBytes(3).toString('hex');
const adminEmail = `admin-${run}@teste.local`;
Object.assign(process.env, {
  NODE_ENV: 'test',
  DATA_CONNECT_EMULATOR_HOST: emulatorHost,
  FIREBASE_PROJECT_ID: process.env.FIREBASE_PROJECT_ID || 'money-rank',
  ADMIN_EMAILS: adminEmail,
  TEACHER_EMAILS: '',
  APP_CHECK_ENFORCEMENT: 'false',
});

const { app } = await import('../backend/render-api/server.mjs');
const server = app.listen(0);
const base = `http://127.0.0.1:${server.address().port}`;

function account(name) {
  return { uid: `${name}-${run}`, email: `${name}-${run}@teste.local` };
}

async function call(who, method, path, body) {
  const response = await fetch(`${base}${path}`, {
    method,
    headers: {
      'content-type': 'application/json',
      'x-test-uid': who.uid,
      'x-test-email': who.email,
      'x-test-app-check': 'valid',
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const payload = await response.json().catch(() => ({}));
  return { status: response.status, payload };
}

async function completeProfile(who, preferredName) {
  const result = await call(who, 'PUT', '/api/me/profile', {
    preferredName, classGroup: 'THIRD_DSA', avatarId: 'CAPI_CIENTISTA',
  });
  assert.equal(result.status, 200, JSON.stringify(result.payload));
  return result.payload.profile;
}

const admin = { uid: `admin-${run}`, email: adminEmail };
const teacher = account('prof');
const invited = account('convidado');
const student = account('aluno');

try {
  const adminProfile = await completeProfile(admin, 'Admin Teste');
  assert.equal(adminProfile.isAdmin, true, 'ADMIN_EMAILS deve marcar o administrador');
  await completeProfile(teacher, 'Prof Teste');

  const denied = await call(teacher, 'GET', '/api/admin/overview');
  assert.equal(denied.status, 403, 'quem não é admin não acessa a administração');

  const school = await call(admin, 'POST', '/api/admin/schools', { name: `Escola Teste ${run}`, city: 'Fortaleza', state: 'CE' });
  assert.equal(school.status, 201, JSON.stringify(school.payload));
  const schoolId = school.payload.school.id;

  const promoted = await call(admin, 'POST', '/api/admin/teachers', { email: teacher.email, schoolId });
  assert.equal(promoted.status, 201, JSON.stringify(promoted.payload));
  assert.equal(promoted.payload.status, 'PROMOTED');

  const invite = await call(admin, 'POST', '/api/admin/teachers', { email: invited.email, schoolId });
  assert.equal(invite.payload.status, 'INVITED');

  // Janela futura aleatória: cada execução usa datas próprias e não colide com
  // períodos de execuções anteriores nem com os dados de uso local.
  const windowStart = Date.UTC(2090, 0, 1) + crypto.randomInt(0, 20_000) * 86_400_000;
  const startsAt = new Date(windowStart).toISOString();
  const endsAt = new Date(windowStart + 2 * 3600_000).toISOString();
  const workshop = await call(teacher, 'POST', '/api/teacher/workshops/standalone', { name: `Oficina ${run}`, startNow: false, startsAt, endsAt });
  assert.equal(workshop.status, 201, JSON.stringify(workshop.payload));
  assert.equal(workshop.payload.workshop.periodScope, 'WORKSHOP');
  assert.equal(workshop.payload.workshop.schoolId, schoolId);
  const eventId = workshop.payload.workshop.id;

  const team = await call(teacher, 'POST', `/api/teacher/workshops/${eventId}/teams`, { name: 'Equipe Ada' });
  assert.equal(team.status, 201, JSON.stringify(team.payload));

  const joined = await call(student, 'POST', '/api/workshop/join', {
    fullName: 'Aluna Teste da Silva', preferredName: 'Aluna', className: '2º A',
    joinCode: team.payload.team.joinCode, avatarId: 'CAPI_MEDICA',
  });
  assert.equal(joined.status, 201, JSON.stringify(joined.payload));
  assert.equal(joined.payload.profile.schoolId, schoolId, 'aluno herda a escola da oficina');

  const invitedProfile = await completeProfile(invited, 'Convidado Teste');
  assert.equal(invitedProfile.role, 'TEACHER', 'convite vira papel de professor no primeiro perfil');
  assert.equal(invitedProfile.schoolId, schoolId);

  const regular = await call(teacher, 'POST', '/api/actions/teacher-period-create', {
    name: `Regular ${run}`,
    startsAt: new Date(windowStart - 3600_000).toISOString(),
    endsAt: new Date(windowStart + 3600_000).toISOString(),
    status: 'DRAFT',
  });
  assert.equal(regular.status, 200, `período regular deve coexistir com a oficina: ${JSON.stringify(regular.payload)}`);
  const regularList = await call(teacher, 'GET', '/api/teacher/periods');
  assert.ok(regularList.payload.periods.every((period) => period.id !== workshop.payload.workshop.competitionPeriodId), 'períodos de oficina não aparecem na lista regular');
  // Encerrar em vez de apagar: DeleteTeacherCompetitionPeriod falha no emulador
  // (CTE com escrita aninhado), defeito anterior registrado em OPEN_DECISIONS.
  await call(teacher, 'POST', '/api/actions/teacher-period-status', { periodId: regular.payload.id, status: 'CLOSED' });

  const overview = await call(admin, 'GET', '/api/admin/overview');
  assert.equal(overview.status, 200, JSON.stringify(overview.payload));
  const node = overview.payload.tree.schools.find((item) => item.id === schoolId);
  const teacherNode = node.teachers.find((item) => item.uid === teacher.uid);
  assert.ok(teacherNode, 'professor aparece na escola');
  assert.deepEqual(teacherNode.dependents.map((item) => item.uid), [student.uid], 'aluno aparece como dependente do professor');
  assert.ok(node.teachers.some((item) => item.uid === invited.uid), 'convidado aparece como professor da escola');

  const revoke = await call(admin, 'DELETE', `/api/admin/teachers/${invited.uid}`);
  assert.equal(revoke.status, 200, JSON.stringify(revoke.payload));

  await call(teacher, 'POST', '/api/actions/teacher-period-status', { periodId: workshop.payload.workshop.competitionPeriodId, status: 'CLOSED' });
  console.log(`Fluxo admin/escolas/oficinas validado no emulador (execução ${run}).`);
} finally {
  server.close();
}
