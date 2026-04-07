import { useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import api from "../../services/api";

export default function StudentAssignments() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;
    (async () => {
      setLoading(true);
      setError("");
      try {
        const { data } = await api.get("/assignments");
        if (!cancelled) setRows(Array.isArray(data) ? data : []);
      } catch (e) {
        if (!cancelled) {
          setError(e.response?.data?.error || "Could not load assignments.");
          setRows([]);
        }
      } finally {
        if (!cancelled) setLoading(false);
      }
    })();
    return () => {
      cancelled = true;
    };
  }, []);

  const columns = [
    { key: "title", label: "Title" },
    { key: "course", label: "Course" },
    { key: "due_date", label: "Due" },
    {
      key: "description",
      label: "Description",
      render: (r) => {
        const d = (r.description || "").trim();
        return d || "—";
      },
    },
    { key: "created_by", label: "Posted by" },
  ];

  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Assignments</h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          All assignments published by faculty.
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
        <RecordTable columns={columns} rows={rows} emptyText="No assignments yet." />
      )}
    </div>
  );
}
