import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

/** Sends users to their own dashboard if they open another role’s URL. */
export default function RoleRoute({ role, children }) {
  const { user, loading } = useAuth();

  if (loading) {
    return (
      <p className="p-6 text-slate-600 dark:text-slate-300">Loading…</p>
    );
  }

  if (!user) {
    return <Navigate to="/login" replace />;
  }

  if (user.role !== role) {
    return <Navigate to={`/${user.role}`} replace />;
  }

  return children;
}
