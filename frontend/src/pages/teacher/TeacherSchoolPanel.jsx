import { useEffect, useState } from 'react';
import { useAuth } from '../../contexts/AuthContext';
import { TeacherPageHeader } from '../../components/teacher/TeacherUi';
import PixelSchoolDashboard from '../../components/ui/pixel-school-dashboard';
import { fetchSchoolAnalytics, fetchSchoolStudents } from '../../services/schoolDashboardService';

const EMPTY = { key: '', analytics: null, students: null, error: '' };

export default function TeacherSchoolPanel() {
  const { aluno } = useAuth();
  const schoolId = aluno?.school_id || '';
  const [days, setDays] = useState(30);
  const [classId, setClassId] = useState('');
  const [result, setResult] = useState(EMPTY);
  const requestKey = `${schoolId}|${days}|${classId}`;

  useEffect(() => {
    if (!schoolId) return undefined;
    let cancelled = false;
    Promise.all([fetchSchoolAnalytics(schoolId, { days, classId }), fetchSchoolStudents(schoolId)])
      .then(([analytics, studentsPayload]) => {
        if (!cancelled) setResult({ key: requestKey, analytics, students: studentsPayload.students || [], error: '' });
      })
      .catch((error) => {
        if (!cancelled) {
          setResult((previous) => ({
            ...previous, key: requestKey, error: error.message || 'Não foi possível carregar o painel da escola.',
          }));
        }
      });
    return () => {
      cancelled = true;
    };
  }, [schoolId, days, classId, requestKey]);

  return (
    <div className="flex flex-col gap-6 text-(--mr-text)">
      <TeacherPageHeader
        title="Painel da escola"
        description="O que cada turma e cada aluno está fazendo no período, comparado com o período anterior. Oficinas não entram nestes números."
      />
      {!schoolId && (
        <p className="text-sm text-(--mr-text-muted)">
          Sua conta ainda não está vinculada a uma escola. Abaixo, um exemplo de como o painel fica com dados.
        </p>
      )}
      <PixelSchoolDashboard
        data={schoolId ? result.analytics : null}
        students={schoolId ? result.students : null}
        loading={Boolean(schoolId) && result.key !== requestKey}
        error={result.error}
        days={days}
        onDaysChange={setDays}
        classId={classId}
        onClassChange={setClassId}
      />
    </div>
  );
}
