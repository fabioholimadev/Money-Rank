// Validações da área administrativa (escolas, professores e vínculos) e da
// criação de oficinas com período próprio. Funções puras para teste isolado.

const UUID_PATTERN = /^[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;
const EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
const BRAZILIAN_STATES = new Set([
  'AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG',
  'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO',
]);

function compactText(value, maxLength) {
  return String(value ?? '').trim().replace(/\s+/g, ' ').slice(0, maxLength);
}

export function isUuid(value) {
  return UUID_PATTERN.test(String(value ?? ''));
}

export function normalizeEmail(value) {
  const email = String(value ?? '').trim().toLowerCase();
  if (!EMAIL_PATTERN.test(email) || email.length > 320) throw new Error('invalid_email');
  return email;
}

export function normalizeSchoolInput(value, { requireActive = false } = {}) {
  const name = compactText(value?.name, 120);
  if (name.length < 3) throw new Error('invalid_school_name');
  const city = compactText(value?.city, 80) || null;
  const state = compactText(value?.state, 2).toUpperCase() || null;
  if (state && !BRAZILIAN_STATES.has(state)) throw new Error('invalid_school_state');
  const result = { name, city, state };
  if (requireActive) result.active = value?.active !== false;
  return result;
}

export function normalizeTeacherAssignment(value) {
  const email = normalizeEmail(value?.email);
  const schoolId = String(value?.schoolId ?? '').trim();
  if (!isUuid(schoolId)) throw new Error('invalid_school_id');
  return { email, schoolId };
}

export function normalizeOptionalSchoolId(value) {
  if (value === null || value === undefined || value === '') return null;
  const schoolId = String(value).trim();
  if (!isUuid(schoolId)) throw new Error('invalid_school_id');
  return schoolId;
}

// Uma oficina independente cria o próprio período. "startNow" ativa a
// oficina imediatamente; caso contrário ela fica agendada para o início.
export function normalizeStandaloneWorkshopInput(value, now = new Date()) {
  const name = compactText(value?.name, 80);
  if (name.length < 3) throw new Error('invalid_workshop_name');
  const startNow = value?.startNow !== false;
  const startsAt = startNow ? new Date(now.getTime() - 60_000) : new Date(String(value?.startsAt ?? ''));
  const endsAt = new Date(String(value?.endsAt ?? ''));
  if (!Number.isFinite(startsAt.getTime())) throw new Error('invalid_workshop_start');
  if (!Number.isFinite(endsAt.getTime())) throw new Error('invalid_workshop_end');
  if (endsAt.getTime() <= startsAt.getTime()) throw new Error('invalid_workshop_window');
  if (endsAt.getTime() <= now.getTime()) throw new Error('workshop_window_in_past');
  if (endsAt.getTime() - startsAt.getTime() > 1000 * 60 * 60 * 24 * 120) {
    throw new Error('workshop_window_too_long');
  }
  const status = startNow || startsAt.getTime() <= now.getTime() ? 'ACTIVE' : 'SCHEDULED';
  return {
    name,
    startsAt: startsAt.toISOString(),
    endsAt: endsAt.toISOString(),
    status,
  };
}

// Agrupa a visão do administrador em escolas → professores → dependentes.
// Um aluno é dependente de um professor quando participou de uma oficina
// criada por ele; alunos da escola sem oficina ficam em "sem professor".
export function buildAdminTree({ schools = [], users = [], invites = [], workshops = [] }) {
  const teachers = users.filter((user) => user.role === 'TEACHER');
  const students = users.filter((user) => user.role !== 'TEACHER');
  const workshopsById = new Map(workshops.map((workshop) => [workshop.id, workshop]));

  const describeStudent = (student) => ({
    uid: student.uid,
    preferredName: student.preferredName,
    classGroup: student.classGroup,
    workshopName: student.workshopName || null,
    workshopTeam: student.workshopTeam || null,
    workshopClassName: student.workshopClassName || null,
    capiCoins: Number(student.capiCoins || 0),
    currentPhase: Number(student.currentPhase || 0),
    schoolId: student.schoolId || null,
    profileCompleted: Boolean(student.profileCompleted),
  });

  const schoolNodes = schools.map((school) => {
    const schoolTeachers = teachers.filter((teacher) => teacher.schoolId === school.id);
    const teacherIds = new Set(schoolTeachers.map((teacher) => teacher.uid));
    const schoolStudents = students.filter((student) => student.schoolId === school.id
      || (student.workshopTeacherUid && teacherIds.has(student.workshopTeacherUid)));
    return {
      ...school,
      teachers: schoolTeachers.map((teacher) => ({
        uid: teacher.uid,
        preferredName: teacher.preferredName,
        email: teacher.email,
        isAdmin: Boolean(teacher.isAdmin),
        workshops: workshops.filter((workshop) => workshop.createdByUid === teacher.uid),
        dependents: schoolStudents
          .filter((student) => student.workshopTeacherUid === teacher.uid)
          .map(describeStudent),
      })),
      unassignedStudents: schoolStudents
        .filter((student) => !student.workshopTeacherUid || !teacherIds.has(student.workshopTeacherUid))
        .map(describeStudent),
      pendingInvites: invites.filter((invite) => invite.schoolId === school.id && !invite.acceptedAt),
    };
  });

  const placedStudents = new Set(schoolNodes.flatMap((school) => [
    ...school.unassignedStudents.map((student) => student.uid),
    ...school.teachers.flatMap((teacher) => teacher.dependents.map((student) => student.uid)),
  ]));

  return {
    schools: schoolNodes,
    teachersWithoutSchool: teachers
      .filter((teacher) => !teacher.schoolId || !schools.some((school) => school.id === teacher.schoolId))
      .map((teacher) => ({
        uid: teacher.uid,
        preferredName: teacher.preferredName,
        email: teacher.email,
        isAdmin: Boolean(teacher.isAdmin),
      })),
    studentsWithoutSchool: students
      .filter((student) => !placedStudents.has(student.uid))
      .map(describeStudent),
    workshopsWithoutSchool: workshops.filter((workshop) => !workshop.schoolId),
    totals: {
      schools: schools.length,
      activeSchools: schools.filter((school) => school.active).length,
      teachers: teachers.length,
      students: students.length,
      workshops: workshopsById.size,
      pendingInvites: invites.filter((invite) => !invite.acceptedAt).length,
    },
  };
}
