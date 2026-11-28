import { Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../contexts/AuthContext';
import {
  canProfileAccessRole,
  getHomePathForProfile,
} from '../lib/roleAccess';

export default function ProtectedRoute({
  children,
  requireCompleteProfile = true,
  requiredRole = null,
  experience = null,
}) {
  const { user, aluno, loading } = useAuth();
  const location = useLocation();

  if (loading) {
    return (
      <div className="flex min-h-screen items-center justify-center bg-(--mr-canvas)">
        <div
          aria-label="Verificando autenticação"
          className="h-10 w-10 animate-spin rounded-full border-4 border-(--mr-border) border-t-(--mr-accent)"
          role="status"
        />
      </div>
    );
  }

  if (!user) {
    return (
      <Navigate
        replace
        state={{ from: location }}
        to="/login"
      />
    );
  }

  if (requireCompleteProfile && !aluno?.profile_complete) {
    return (
      <Navigate
        replace
        state={{ from: location }}
        to="/completar-perfil"
      />
    );
  }

  if (!canProfileAccessRole(aluno, requiredRole)) {
    return <Navigate replace to={getHomePathForProfile(aluno)} />;
  }

  if (experience === 'WORKSHOP' && !aluno?.workshop) {
    return <Navigate replace to="/trilha" />;
  }

  if (experience === 'REGULAR' && aluno?.workshop) {
    return <Navigate replace to="/trilha/oficina" />;
  }

  if (!requireCompleteProfile && aluno?.profile_complete) {
    return <Navigate replace to={getHomePathForProfile(aluno)} />;
  }

  return children;
}
