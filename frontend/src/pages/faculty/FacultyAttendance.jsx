import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  inputClass,
  labelClass,
  selectClass,
} from "../../components/modules/formStyles";
import { useAuth } from "../../context/AuthContext";
import api from "../../services/api";

const emptyForm = () => ({
  course: "",
  student_username: "",
  status: "present",
  date: new Date().toISOString().slice(0, 10),
});

export default function FacultyAttendance() {
  const { user } = useAuth();
  const [form, setForm] = useState(emptyForm);
  const [rows, setRows] = useState([]);
  const [listLoading, setListLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const loadList = useCallback(async () => {
    setListLoading(true);
    try {
      const { data } = await api.get("/attendance");
      setRows(Array.isArray(data) ? data : []);
    } catch (e) {
      setRows([]);
    } finally {
      setListLoading(false);
    }
  }, []);

  useEffect(() => {
    loadList();
  }, [loadList]);

  const onSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");
    if (!user?.username) {
      setError("Not signed in.");
      return;
    }
    setSubmitting(true);
    try {
      await api.post("/attendance", {
        course: form.course.trim(),
        student_username: form.student_username.trim(),
        status: form.status.trim(),
        date: form.date.trim(),
        marked_by: user.username,
      });
      setSuccess("Attendance saved.");
      setForm(emptyForm());
      await loadList();
    } catch (err) {
      setError(err.response?.data?.error || "Could not save attendance.");
    } finally {
      setSubmitting(false);
    }
  };

  const columns = [
    { key: "date", label: "Date", nowrap: true },
    { key: "course", label: "Course", nowrap: true },
    { key: "student_username", label: "Student", nowrap: true },
    { key: "status", label: "Status", nowrap: true },
    { key: "marked_by", label: "Marked by", nowrap: true },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
          Mark attendance
        </h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Submit one record per student per class session.
        </p>
      </div>

      <form
        onSubmit={onSubmit}
        className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900"
      >
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="att-course">
              Course
            </label>
            <input
              id="att-course"
              required
              value={form.course}
              onChange={(e) => setForm((f) => ({ ...f, course: e.target.value }))}
              className={inputClass}
              placeholder="e.g. CS101"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="att-student">
              Student username
            </label>
            <input
              id="att-student"
              required
              value={form.student_username}
              onChange={(e) =>
                setForm((f) => ({ ...f, student_username: e.target.value }))
              }
              className={inputClass}
              placeholder="student"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="att-date">
              Date
            </label>
            <input
              id="att-date"
              type="date"
              required
              value={form.date}
              onChange={(e) => setForm((f) => ({ ...f, date: e.target.value }))}
              className={inputClass}
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="att-status">
              Status
            </label>
            <select
              id="att-status"
              value={form.status}
              onChange={(e) => setForm((f) => ({ ...f, status: e.target.value }))}
              className={selectClass}
            >
              <option value="present">Present</option>
              <option value="absent">Absent</option>
              <option value="late">Late</option>
              <option value="excused">Excused</option>
            </select>
          </div>
        </div>
        {error && (
          <p className="text-sm text-red-600 dark:text-red-400">{error}</p>
        )}
        {success && (
          <p className="text-sm text-green-700 dark:text-green-400">{success}</p>
        )}
        <button type="submit" disabled={submitting} className={btnPrimaryClass}>
          {submitting ? "Saving…" : "Save attendance"}
        </button>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">
          All attendance records
        </h3>
        {listLoading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable
            columns={columns}
            rows={rows}
            emptyText="No attendance in the system yet."
          />
        )}
      </div>
    </div>
  );
}
