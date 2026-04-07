import { useAuth } from "../../context/AuthContext";
import { useEffect, useState } from "react";
import api from "../../services/api";

/** Landing card for each role’s dashboard index (modules added later). */
export default function PortalDashboardHome() {
  const { user } = useAuth();
  const [announcements, setAnnouncements] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      try {
        const { data } = await api.get("/announcements");
        const items = Array.isArray(data) ? data : [];
        if (user?.role === "student") {
          setAnnouncements(items.filter((item) => item.target === "students" || item.target === "both"));
        } else if (user?.role === "faculty") {
          setAnnouncements(items.filter((item) => item.target === "faculty" || item.target === "both"));
        } else {
          setAnnouncements(items);
        }
      } catch {
        setAnnouncements([]);
      } finally {
        setLoading(false);
      }
    };
    load();
  }, [user?.role]);

  return (
    <div className="space-y-4">
      <div className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
          Welcome, {user?.display_name || user?.username}
        </h2>
        <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">
          Use the sidebar to open your modules. Announcements below are shown according to your role.
        </p>
      </div>

      <div className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
        <h3 className="text-base font-semibold text-slate-900 dark:text-slate-100">Announcements</h3>
        {loading ? (
          <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">Loading announcements…</p>
        ) : announcements.length === 0 ? (
          <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">No announcements yet.</p>
        ) : (
          <ul className="mt-3 space-y-3">
            {announcements.map((item) => (
              <li key={item.id} className="rounded-md border border-slate-200 bg-slate-50 p-3 dark:border-slate-700 dark:bg-slate-900">
                <strong className="block text-sm text-slate-900 dark:text-slate-100">{item.title}</strong>
                <p className="text-sm text-slate-600 dark:text-slate-300">{item.message}</p>
                <small className="text-xs text-slate-500 dark:text-slate-400">Target: {item.target} - {new Date(item.created_at).toLocaleString()}</small>
              </li>
            ))}
          </ul>
        )}
      </div>
    </div>
  );
}
