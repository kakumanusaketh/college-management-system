import { BrowserRouter, Navigate, Route, Routes } from "react-router-dom";
import PortalLayout from "./components/portal/PortalLayout";
import ProtectedRoute from "./components/ProtectedRoute";
import RoleRoute from "./components/RoleRoute";
import { AuthProvider, useAuth } from "./context/AuthContext";
import { ThemeProvider } from "./context/ThemeContext";
import Login from "./pages/Login";
import ModulePlaceholder from "./pages/portal/ModulePlaceholder";
import PortalDashboardHome from "./pages/portal/PortalDashboardHome";
import StudentAssignments from "./pages/student/StudentAssignments";
import StudentAttendance from "./pages/student/StudentAttendance";
import StudentMarks from "./pages/student/StudentMarks";
import StudentTimetable from "./pages/student/StudentTimetable";
import StudentCourses from "./pages/student/StudentCourses";
import FacultyAssignments from "./pages/faculty/FacultyAssignments";
import FacultyAttendance from "./pages/faculty/FacultyAttendance";
import FacultyMarks from "./pages/faculty/FacultyMarks";
import AdminStudents from "./pages/admin/AdminStudents";
import AdminFaculty from "./pages/admin/AdminFaculty";
import AdminCourses from "./pages/admin/AdminCourses";
import AdminAnnouncements from "./pages/admin/AdminAnnouncements";

function HomeRedirect() {
  const { user, loading } = useAuth();
  if (loading) {
    return (
      <p className="p-6 text-slate-600 dark:text-slate-300">Loading…</p>
    );
  }
  if (!user) return <Navigate to="/login" replace />;
  return <Navigate to={`/${user.role}`} replace />;
}

function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomeRedirect />} />
        <Route path="/login" element={<Login />} />

        <Route
          path="/student"
          element={
            <ProtectedRoute>
              <RoleRoute role="student">
                <PortalLayout basePath="/student" />
              </RoleRoute>
            </ProtectedRoute>
          }
        >
          <Route index element={<PortalDashboardHome />} />
          <Route path="attendance" element={<StudentAttendance />} />
          <Route path="marks" element={<StudentMarks />} />
          <Route path="assignments" element={<StudentAssignments />} />
          <Route path="timetable" element={<StudentTimetable />} />          <Route path="courses" element={<StudentCourses />} />        </Route>

        <Route
          path="/faculty"
          element={
            <ProtectedRoute>
              <RoleRoute role="faculty">
                <PortalLayout basePath="/faculty" />
              </RoleRoute>
            </ProtectedRoute>
          }
        >
          <Route index element={<PortalDashboardHome />} />
          <Route path="attendance" element={<FacultyAttendance />} />
          <Route path="marks" element={<FacultyMarks />} />
          <Route path="assignments" element={<FacultyAssignments />} />
          <Route
            path="timetable"
            element={<ModulePlaceholder title="Timetable" />}
          />
        </Route>

        <Route
          path="/admin"
          element={
            <ProtectedRoute>
              <RoleRoute role="admin">
                <PortalLayout basePath="/admin" />
              </RoleRoute>
            </ProtectedRoute>
          }
        >
          <Route index element={<PortalDashboardHome />} />
          <Route path="students" element={<AdminStudents />} />
          <Route path="faculty" element={<AdminFaculty />} />
          <Route path="courses" element={<AdminCourses />} />
          <Route path="announcements" element={<AdminAnnouncements />} />
        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default function App() {
  return (
    <ThemeProvider>
      <AuthProvider>
        <AppRoutes />
      </AuthProvider>
    </ThemeProvider>
  );
}
