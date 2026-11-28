/* eslint-disable react-refresh/only-export-components */
import { createContext, useCallback, useContext, useEffect, useMemo, useState } from 'react';
import { Outlet } from 'react-router-dom';
import { fetchAdminOverview } from '../services/adminService';

const AdminWorkspaceContext = createContext(null);

const EMPTY = { schools: [], users: [], invites: [], workshops: [], tree: null };

export function AdminWorkspaceProvider({ children }) {
  const [overview, setOverview] = useState(EMPTY);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [notice, setNotice] = useState('');

  const reload = useCallback(async () => {
    setLoading(true);
    try {
      setOverview({ ...EMPTY, ...(await fetchAdminOverview()) });
      setError('');
    } catch (cause) {
      setError(cause?.message || 'Não foi possível carregar a administração.');
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    let active = true;
    fetchAdminOverview()
      .then((data) => { if (active) setOverview({ ...EMPTY, ...data }); })
      .catch((cause) => { if (active) setError(cause?.message || 'Não foi possível carregar a administração.'); })
      .finally(() => { if (active) setLoading(false); });
    return () => { active = false; };
  }, []);

  // Executa uma ação administrativa, mostra o resultado e recarrega a visão.
  const run = useCallback(async (action, successMessage) => {
    setError('');
    setNotice('');
    try {
      const result = await action();
      await reload();
      setNotice(typeof successMessage === 'function' ? successMessage(result) : successMessage);
      return result;
    } catch (cause) {
      setError(cause?.message || 'A operação não foi concluída.');
      return null;
    }
  }, [reload]);

  const schoolsById = useMemo(() => new Map(overview.schools.map((school) => [school.id, school])), [overview.schools]);

  const value = useMemo(() => ({
    ...overview, schoolsById, loading, error, notice, setNotice, setError, reload, run,
  }), [overview, schoolsById, loading, error, notice, reload, run]);

  return (
    <AdminWorkspaceContext.Provider value={value}>
      {children ?? <Outlet />}
    </AdminWorkspaceContext.Provider>
  );
}

export function useAdminWorkspace() {
  const context = useContext(AdminWorkspaceContext);
  if (!context) throw new Error('useAdminWorkspace precisa do AdminWorkspaceProvider.');
  return context;
}
