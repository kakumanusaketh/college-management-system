import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  inputClass,
  labelClass,
  textareaClass,
} from "../../components/modules/formStyles";
import { useAuth } from "../../context/AuthContext";
import api from "../../services/api";

const emptyForm = () => ({
  title: "",
  course: "",
  due_date: "",
  description: "",
});

export default function FacultyAssignments() {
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
      const { data } = await api.get("/assignments");
      setRows(Array.isArray(data) ? data : []);
    } catch {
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
      await api.post("/assignments", {
        title: form.title.trim(),
        course: form.course.trim(),
        due_date: form.due_date.trim(),
        description: form.description.trim(),
        created_by: user.username,
      });
      setSuccess("Assignment created.");
      setForm(emptyForm());
      await loadList();
    } catch (err) {
      setError(err.response?.data?.error || "Could not create assignment.");
    } finally {
      setSubmitting(false);
    }
  };

  const columns = [
    { key: "title", label: "Title" },
    { key: "course", label: "Course", nowrap: true },
    { key: "due_date", label: "Due", nowrap: true },
    {
      key: "description",
      label: "Description",
      render: (r) => (r.description || "").trim() || "—",
    },
    { key: "created_by", label: "Posted by", nowrap: true },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
          Create assignment
        </h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Students will see this on their assignments page.
        </p>
      </div>

      <form
        onSubmit={onSubmit}
        className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900"
      >
        <div>
          <label className={labelClass} htmlFor="as-title">
            Title
          </label>
          <input
            id="as-title"
            required
            value={form.title}
            onChange={(e) => setForm((f) => ({ ...f, title: e.target.value }))}
            className={inputClass}
            placeholder="Assignment title"
          />
        </div>
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label className={labelClass} htmlFor="as-course">
              Course
            </label>
            <input
              id="as-course"
              required
              value={form.course}
              onChange={(e) => setForm((f) => ({ ...f, course: e.target.value }))}
              className={inputClass}
              placeholder="e.g. CS101"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="as-due">
              Due date
            </label>
            <input
              id="as-due"
              type="date"
              required
              value={form.due_date}
              onChange={(e) => setForm((f) => ({ ...f, due_date: e.target.value }))}
              className={inputClass}
            />
          </div>
        </div>
        <div>
          <label className={labelClass} htmlFor="as-desc">
            Description <span className="font-normal text-slate-500">(optional)</span>
          </label>
          <textarea
            id="as-desc"
            value={form.description}
            onChange={(e) => setForm((f) => ({ ...f, description: e.target.value }))}
            className={textareaClass}
            placeholder="Instructions, links, etc."
            rows={4}
          />
        </div>
        {error && (
          <p className="text-sm text-red-600 dark:text-red-400">{error}</p>
        )}
        {success && (
          <p className="text-sm text-green-700 dark:text-green-400">{success}</p>
        )}
        <button type="submit" disabled={submitting} className={btnPrimaryClass}>
          {submitting ? "Creating…" : "Create assignment"}
        </button>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">
          All assignments
        </h3>
        {listLoading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable columns={columns} rows={rows} emptyText="No assignments yet." />
        )}
      </div>
    </div>
  );
}
