export const USER_ROLES = Object.freeze({
  STUDENT: 'STUDENT',
  TEACHER: 'TEACHER',
  ADMIN: 'ADMIN',
});

export function isProfileAdmin(profile) {
  return profile?.is_admin === true;
}

// Papel pedagógico (aluno ou professor). Administração é um sinalizador à
// parte para que o mesmo professor possa administrar escolas.
export function getProfileRole(profile) {
  return profile?.role === USER_ROLES.TEACHER ? USER_ROLES.TEACHER : USER_ROLES.STUDENT;
}

export function getHomePathForProfile(profile) {
  if (getProfileRole(profile) === USER_ROLES.TEACHER) return '/professor';
  if (isProfileAdmin(profile)) return '/admin';
  return profile?.workshop ? '/trilha/oficina' : '/student';
}

export function canProfileAccessRole(profile, requiredRole) {
  if (!requiredRole) return true;
  if (requiredRole === USER_ROLES.ADMIN) return isProfileAdmin(profile);
  return getProfileRole(profile) === requiredRole;
}
