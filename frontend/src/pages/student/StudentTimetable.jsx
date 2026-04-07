import { useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import api from "../../services/api";

export default function StudentTimetable() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    let cancelled = false;
    (async () => {
      setLoading(true);
      setError("");
      try {
        const { data } = await api.get("/timetable");
        if (!cancelled) setRows(Array.isArray(data) ? data : []);
      } catch (e) {
        if (!cancelled) {
          setError(e.response?.data?.error || "Could not load timetable.");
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
    { key: "day", label: "Day" },
    { key: "time_slot", label: "Time" },
    { key: "course", label: "Course" },
    { key: "room", label: "Room" },
    { key: "faculty_username", label: "Faculty" },
  ];

  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Timetable</h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          College-wide schedule (read-only).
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
        <RecordTable columns={columns} rows={rows} emptyText="No timetable entries yet." />
      )}
    </div>
  );
}
