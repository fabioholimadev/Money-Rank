import { BrowserRouter as Router, Navigate, Outlet, Routes, Route } from 'react-router-dom';

// Páginas públicas
import LandingPage from './pages/LandingPage';
import Login from './pages/Login';
import CompleteProfile from './pages/CompleteProfile';
import Privacidade from './pages/Privacidade';
import Consentimento from './pages/Consentimento';
import ConsentGate from './components/ConsentGate';

// Páginas protegidas
import StudentDashboard from './pages/StudentDashboard';
import TrilhaHub from './pages/Trilha/TrilhaHub';
import ConteudoIntroducao from './pages/Trilha/SaudeConsumo/Introducao/Conteudo';
import ConteudoPerigoDoce from './pages/Trilha/SaudeConsumo/PerigoDoce/Conteudo';
import AtividadeQuiz from './pages/Trilha/SaudeConsumo/PerigoDoce/AtividadeQuiz';
import ConteudoCustoVicio from './pages/Trilha/SaudeConsumo/CustoVicio/Conteudo';
import AtividadeCaso from './pages/Trilha/SaudeConsumo/CustoVicio/AtividadeCaso';
import ConteudoIlusaoDinheiro from './pages/Trilha/SaudeConsumo/IlusaoDinheiro/Conteudo';
import AtividadeCaminhos from './pages/Trilha/SaudeConsumo/IlusaoDinheiro/AtividadeCaminhos';
import ConteudoEngenhariaDesejo from './pages/Trilha/SaudeConsumo/EngenhariaDesejo/Conteudo';
import AtividadeFatoFake from './pages/Trilha/SaudeConsumo/EngenhariaDesejo/AtividadeFatoFake';
import Ranking from './pages/Ranking';
import Perfil from './pages/Perfil';
import TeacherOverview from './pages/teacher/TeacherOverview';
import TeacherStudents from './pages/teacher/TeacherStudents';
import TeacherActivities from './pages/teacher/TeacherActivities';
import TeacherPeriods from './pages/teacher/TeacherPeriods';
import TeacherWorkshops from './pages/teacher/TeacherWorkshops';
import TeacherSystem from './pages/teacher/TeacherSystem';
import AdminOverview from './pages/admin/AdminOverview';
import AdminSchools from './pages/admin/AdminSchools';
import AdminTeachers from './pages/admin/AdminTeachers';
import AdminStudents from './pages/admin/AdminStudents';
import AdminWorkshops from './pages/admin/AdminWorkshops';
import AdminAccess from './pages/admin/AdminAccess';
import { TeacherWorkspaceProvider } from './contexts/TeacherWorkspaceContext';
import { AdminWorkspaceProvider } from './contexts/AdminWorkspaceContext';
import TeacherStudio from './pages/TeacherStudio';
import TeacherTestActivity from './pages/TeacherTestActivity';
import TeacherStudentPreview from './pages/TeacherStudentPreview';
import WorkshopTrail from './pages/Trilha/WorkshopTrail';
import WorkshopActivity from './pages/Trilha/WorkshopActivity';
import WorkshopRanking from './pages/WorkshopRanking';

// Infraestrutura de layout
import TeacherSchoolPanel from './pages/teacher/TeacherSchoolPanel';
import TeacherSchoolRanking from './pages/teacher/TeacherSchoolRanking';
import ProtectedRoute from './components/ProtectedRoute';
import Layout from './components/Layout';
import { USER_ROLES } from './lib/roleAccess';

function App() {
  return (
    <Router>
      <Routes>
        {/* ── Rotas públicas (sem TopBar / BottomNav) ──────────────────── */}
        <Route path="/" element={<LandingPage />} />
        <Route path="/login" element={<Login />} />
        <Route path="/privacidade" element={<Privacidade />} />
        <Route
          path="/completar-perfil"
          element={
            <ProtectedRoute requireCompleteProfile={false}>
              <CompleteProfile />
            </ProtectedRoute>
          }
        />
        <Route
          path="/consentimento"
          element={
            <ProtectedRoute requiredRole={USER_ROLES.STUDENT}>
              <Consentimento />
            </ProtectedRoute>
          }
        />
        <Route path="/cadastro" element={<Navigate to="/login" replace />} />
        <Route path="/esqueci-senha" element={<Navigate to="/login" replace />} />
        <Route path="/redefinir-senha" element={<Navigate to="/login" replace />} />

        {/* ── Rotas protegidas (com Layout = TopBar + BottomNav) ─────────── */}
        <Route
          element={
            <ProtectedRoute requiredRole={USER_ROLES.STUDENT}>
              <Layout />
            </ProtectedRoute>
          }
        >
          <Route element={<ProtectedRoute experience="REGULAR"><ConsentGate /></ProtectedRoute>}>
            <Route path="/student" element={<StudentDashboard />} />
            <Route path="/trilha" element={<TrilhaHub />} />
            <Route path="/trilha/saude-consumo/introducao/conteudo" element={<ConteudoIntroducao />} />
            <Route path="/trilha/saude-consumo/perigo-doce/conteudo" element={<ConteudoPerigoDoce />} />
            <Route path="/trilha/saude-consumo/perigo-doce/atividade" element={<AtividadeQuiz />} />
            <Route path="/trilha/saude-consumo/custo-vicio/conteudo" element={<ConteudoCustoVicio />} />
            <Route path="/trilha/saude-consumo/custo-vicio/atividade" element={<AtividadeCaso />} />
            <Route path="/trilha/saude-consumo/ilusao-dinheiro/conteudo" element={<ConteudoIlusaoDinheiro />} />
            <Route path="/trilha/saude-consumo/ilusao-dinheiro/atividade" element={<AtividadeCaminhos />} />
            <Route path="/trilha/saude-consumo/engenharia-desejo/conteudo" element={<ConteudoEngenhariaDesejo />} />
            <Route path="/trilha/saude-consumo/engenharia-desejo/atividade" element={<AtividadeFatoFake />} />
            <Route path="/ranking" element={<Ranking />} />
          </Route>
          <Route element={<ProtectedRoute experience="WORKSHOP"><Outlet /></ProtectedRoute>}>
            <Route path="/trilha/oficina" element={<WorkshopTrail />} />
            <Route path="/trilha/oficina/atividades/:activityKey" element={<WorkshopActivity />} />
            <Route path="/ranking/oficina" element={<WorkshopRanking />} />
          </Route>
          <Route path="/perfil" element={<Perfil />} />
        </Route>
        <Route
          element={
            <ProtectedRoute requiredRole={USER_ROLES.TEACHER}>
              <Layout />
            </ProtectedRoute>
          }
        >
          <Route element={<TeacherWorkspaceProvider />}>
            <Route path="/professor" element={<TeacherOverview />} />
            <Route path="/professor/alunos" element={<TeacherStudents />} />
            <Route path="/professor/escola" element={<TeacherSchoolPanel />} />
            <Route path="/professor/atividades" element={<TeacherActivities />} />
            <Route path="/professor/periodos" element={<TeacherPeriods />} />
          </Route>
          <Route path="/professor/turmas" element={<TeacherSchoolRanking />} />
          <Route path="/professor/oficinas" element={<TeacherWorkshops />} />
          <Route path="/professor/oficinas/:eventId" element={<TeacherWorkshops />} />
          <Route path="/professor/sistema" element={<TeacherSystem />} />
          <Route path="/professor/estudio" element={<TeacherStudio />} />
          <Route path="/professor/visao-aluno" element={<TeacherStudentPreview />} />
          <Route
            path="/professor/visao-aluno/oficina/atividades/:activityKey"
            element={<WorkshopActivity testMode />}
          />
          <Route path="/professor/teste/:phase" element={<TeacherTestActivity />} />
        </Route>
        <Route
          element={
            <ProtectedRoute requiredRole={USER_ROLES.ADMIN}>
              <Layout />
            </ProtectedRoute>
          }
        >
          <Route element={<AdminWorkspaceProvider />}>
            <Route path="/admin" element={<AdminOverview />} />
            <Route path="/admin/escolas" element={<AdminSchools />} />
            <Route path="/admin/professores" element={<AdminTeachers />} />
            <Route path="/admin/alunos" element={<AdminStudents />} />
            <Route path="/admin/oficinas" element={<AdminWorkshops />} />
            <Route path="/admin/acessos" element={<AdminAccess />} />
          </Route>
        </Route>
        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </Router>
  );
}

export default App;
