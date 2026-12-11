import SystemDiagnosticsPanel from '../../components/SystemDiagnosticsPanel';
import TestModePanel from '../../components/TestModePanel';
import { TeacherPageHeader } from '../../components/teacher/TeacherUi';

export default function TeacherSystem() {
  return (
    <div className="text-(--mr-text)">
      <TeacherPageHeader
        title="Sistema e testes"
        description="Diagnóstico da API e do banco, e modo de teste para experimentar atividades sem alterar saldos, progresso ou rankings."
      />
      <TestModePanel />
      <SystemDiagnosticsPanel />
    </div>
  );
}
