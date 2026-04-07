import { useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import { useAuth } from "../../context/AuthContext";
import api from "../../services/api";

export default function StudentMarks() {
  const { user } = useAuth();
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!user?.username) {
      setLoading(false);
      setError("Missing user session.");
      return;
    }
    let cancelled = false;
    (async () => {
      setLoading(true);
      setError("");
      try {
        const { data } = await api.get("/marks", {
          params: { student: user.username },
        });
        if (!cancelled) setRows(Array.isArray(data) ? data : []);
      } catch (e) {
        if (!cancelled) {
          setError(e.response?.data?.error || "Could not load marks.");
          setRows([]);
        }
      } finally {
        if (!cancelled) setLoading(false);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [user?.username]);

  const columns = [
    { key: "course", label: "Course" },
    {
      key: "score",
      label: "Score",
      render: (r) =>
        r.max_score != null ? `${r.score} / ${r.max_score}` : String(r.score ?? "—"),
    },
    { key: "marked_by", label: "Graded by" },
  ];

  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">My marks</h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Grades recorded for your account.
        </p>
      </div>
      {loading && (
        <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
      )}
      {error && (
        <p className="rounded-md border border-red-200 bg-red-50 px-3 py-2 text-sm text-red-800 dark:border-red-900 dark:bg-red-950/40 dark:text-red-200">
          {error}
        </p>
      )}
      {!loading && !error && (
        <RecordTable columns={columns} rows={rows} emptyText="No marks posted yet." />
      )}
    </div>
  );
}
