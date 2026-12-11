/* eslint-disable react-refresh/only-export-components */
import { createContext, useCallback, useContext, useEffect, useMemo, useRef, useState } from 'react';
import { Outlet } from 'react-router-dom';
import {
  fetchTeacherDashboard,
  fetchTeacherPeriods,
} from '../services/teacherAnalyticsService';
import { setTeacherCompetitionPeriodStatus } from '../services/teacherCompetitionService';
import { buildTeacherDashboardCsvExport } from '../lib/teacherSpreadsheetExport';

const STORAGE_KEY = 'money-rank-teacher-period';
const TeacherWorkspaceContext = createContext(null);

export function choosePeriodId(availablePeriods, currentId = '') {
  if (availablePeriods.some((period) => period.id === currentId)) return currentId;
  return (
    availablePeriods.find((period) => period.status === 'ACTIVE')?.id ||
    availablePeriods.find((period) => period.status === 'SCHEDULED')?.id ||
    availablePeriods[0]?.id ||
    ''
  );
}

function readStoredPeriod() {
  try {
    return window.sessionStorage.getItem(STORAGE_KEY) || '';
  } catch {
    return '';
  }
}

function downloadFile({ content, mimeType, fileName }) {
  const url = URL.createObjectURL(new Blob([content], { type: mimeType }));
  const link = document.createElement('a');
  link.href = url;
  link.download = fileName;
  document.body.append(link);
  link.click();
  link.remove();
  window.setTimeout(() => URL.revokeObjectURL(url), 0);
}

// Estado compartilhado pelas abas do professor: o período regular escolhido
// vale para Visão geral, Alunos e Atividades sem recarregar a cada troca.
export function TeacherWorkspaceProvider({ children }) {
  const [periods, setPeriods] = useState([]);
  const [selectedPeriodId, setSelectedPeriodIdState] = useState(readStoredPeriod);
  const [dashboard, setDashboard] = useState(null);
  const [isLoadingPeriods, setIsLoadingPeriods] = useState(true);
  const [isLoadingDashboard, setIsLoadingDashboard] = useState(() => Boolean(readStoredPeriod()));
  const selectedRef = useRef(selectedPeriodId);
  const [errorMessage, setErrorMessage] = useState('');
  const [isChangingStatus, setIsChangingStatus] = useState(false);

  const setSelectedPeriodId = useCallback((periodId) => {
    // O carregamento só é sinalizado quando o período muda de fato: o efeito
    // abaixo busca o painel e desliga o indicador ao terminar.
    if (periodId !== selectedRef.current) {
      selectedRef.current = periodId;
      setIsLoadingDashboard(Boolean(periodId));
    }
    setSelectedPeriodIdState(periodId);
    try {
      window.sessionStorage.setItem(STORAGE_KEY, periodId || '');
    } catch {
      // A seleção vale só nesta página.
    }
  }, []);

  const loadPeriods = useCallback(async (preferredId) => {
    setIsLoadingPeriods(true);
    try {
      const available = await fetchTeacherPeriods();
      setPeriods(available);
      const next = choosePeriodId(available, preferredId ?? readStoredPeriod());
      setSelectedPeriodId(next);
      setErrorMessage('');
      return next;
    } catch (error) {
      setPeriods([]);
      setErrorMessage(error?.message || 'Não foi possível consultar os períodos.');
      return '';
    } finally {
      setIsLoadingPeriods(false);
    }
  }, [setSelectedPeriodId]);

  const loadDashboard = useCallback(async (periodId) => {
    if (!periodId) {
      setDashboard(null);
      return;
    }
    setIsLoadingDashboard(true);
    try {
      setDashboard(await fetchTeacherDashboard(periodId));
      setErrorMessage('');
    } catch (error) {
      setDashboard(null);
      setErrorMessage(error?.message || 'Não foi possível preparar o painel.');
    } finally {
      setIsLoadingDashboard(false);
    }
  }, []);

  useEffect(() => {
    let active = true;
    fetchTeacherPeriods()
      .then((available) => {
        if (!active) return;
        setPeriods(available);
        setSelectedPeriodId(choosePeriodId(available, readStoredPeriod()));
      })
      .catch((error) => {
        if (active) setErrorMessage(error?.message || 'Não foi possível consultar os períodos.');
      })
      .finally(() => { if (active) setIsLoadingPeriods(false); });
    return () => { active = false; };
  }, [setSelectedPeriodId]);

  useEffect(() => {
    if (!selectedPeriodId) return undefined;
    let active = true;
    fetchTeacherDashboard(selectedPeriodId)
      .then((data) => { if (active) { setDashboard(data); setErrorMessage(''); } })
      .catch((error) => {
        if (!active) return;
        setDashboard(null);
        setErrorMessage(error?.message || 'Não foi possível preparar o painel.');
      })
      .finally(() => { if (active) setIsLoadingDashboard(false); });
    return () => { active = false; };
  }, [selectedPeriodId]);

  const refresh = useCallback(async () => {
    const next = await loadPeriods(selectedPeriodId);
    await loadDashboard(next);
  }, [loadDashboard, loadPeriods, selectedPeriodId]);

  const handlePeriodChanged = useCallback(async (changedPeriod) => {
    const next = await loadPeriods(changedPeriod?.id || selectedPeriodId);
    await loadDashboard(next);
  }, [loadDashboard, loadPeriods, selectedPeriodId]);

  const selectedPeriod = periods.find((period) => period.id === selectedPeriodId) || null;

  const toggleSelectedPeriod = useCallback(async () => {
    if (!selectedPeriod || selectedPeriod.status === 'CLOSED') return;
    const nextStatus = selectedPeriod.status === 'ACTIVE' ? 'PAUSED' : 'ACTIVE';
    setIsChangingStatus(true);
    setErrorMessage('');
    try {
      const changed = await setTeacherCompetitionPeriodStatus({ periodId: selectedPeriod.id, status: nextStatus });
      await handlePeriodChanged(changed);
    } catch (error) {
      setErrorMessage(error?.message || 'Não foi possível alterar o funcionamento do período.');
    } finally {
      setIsChangingStatus(false);
    }
  }, [handlePeriodChanged, selectedPeriod]);

  const exportRegularCsv = useCallback(() => {
    setErrorMessage('');
    try {
      downloadFile(buildTeacherDashboardCsvExport({ period: selectedPeriod, dashboard }));
    } catch (error) {
      setErrorMessage(error?.message || 'Não foi possível exportar os dados.');
    }
  }, [dashboard, selectedPeriod]);

  const value = useMemo(() => ({
    periods,
    selectedPeriod,
    selectedPeriodId,
    setSelectedPeriodId,
    dashboard,
    isLoadingPeriods,
    isLoadingDashboard,
    isChangingStatus,
    errorMessage,
    setErrorMessage,
    refresh,
    handlePeriodChanged,
    toggleSelectedPeriod,
    exportRegularCsv,
  }), [
    periods, selectedPeriod, selectedPeriodId, setSelectedPeriodId, dashboard,
    isLoadingPeriods, isLoadingDashboard, isChangingStatus, errorMessage,
    refresh, handlePeriodChanged, toggleSelectedPeriod, exportRegularCsv,
  ]);

  return (
    <TeacherWorkspaceContext.Provider value={value}>
      {children ?? <Outlet />}
    </TeacherWorkspaceContext.Provider>
  );
}

export function useTeacherWorkspace() {
  const context = useContext(TeacherWorkspaceContext);
  if (!context) throw new Error('useTeacherWorkspace precisa do TeacherWorkspaceProvider.');
  return context;
}
