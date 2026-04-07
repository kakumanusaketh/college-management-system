import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  btnSecondaryClass,
  inputClass,
  labelClass,
  selectClass,
  textareaClass,
} from "../../components/modules/formStyles";
import api from "../../services/api";

const emptyForm = { title: "", message: "", target: "both" };

export default function AdminAnnouncements() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [form, setForm] = useState(emptyForm);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const loadAnnouncements = useCallback(async () => {
    setLoading(true);
    try {
      const { data } = await api.get("/announcements");
      setRows(Array.isArray(data) ? data : []);
    } catch {
      setRows([]);
      setError("Failed to load announcements.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadAnnouncements();
  }, [loadAnnouncements]);

  const resetForm = () => {
    setForm(emptyForm);
    setError("");
    setSuccess("");
  };

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");

    const title = (form.title || "").trim();
    const message = (form.message || "").trim();
    const target = (form.target || "").trim();

    if (!title || !message || !["students", "faculty", "both"].includes(target)) {
      setError("Title, message and valid target required.");
      return;
    }

    setSubmitting(true);
    try {
      await api.post("/announcements", { title, message, target });
      setSuccess("Announcement created.");
      resetForm();
      await loadAnnouncements();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to create announcement.");
    } finally {
      setSubmitting(false);
    }
  };

  const columns = [
    { key: "id", label: "ID", nowrap: true },
    { key: "title", label: "Title" },
    { key: "message", label: "Message" },
    { key: "target", label: "Target" },
    { key: "created_at", label: "Created" },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Announcements</h2>
        <p className="text-sm text-slate-600 dark:text-slate-400">
          Create announcements for students and faculty.
        </p>
      </div>

      <form onSubmit={submit} className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="announcement-title">Title</label>
            <input
              id="announcement-title"
              className={inputClass}
              value={form.title}
              onChange={(e) => setForm((f) => ({ ...f, title: e.target.value }))}
              placeholder="Important update"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="announcement-message">Message</label>
            <textarea
              id="announcement-message"
              className={textareaClass}
              value={form.message}
              onChange={(e) => setForm((f) => ({ ...f, message: e.target.value }))}
              placeholder="Your message to students and/or faculty"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="announcement-target">Target</label>
            <select
              id="announcement-target"
              className={selectClass}
              value={form.target}
              onChange={(e) => setForm((f) => ({ ...f, target: e.target.value }))}
            >
              <option value="students">Students</option>
              <option value="faculty">Faculty</option>
              <option value="both">Both</option>
            </select>
          </div>
        </div>

        {error && <p className="text-sm text-red-600 dark:text-red-400">{error}</p>}
        {success && <p className="text-sm text-green-700 dark:text-green-400">{success}</p>}

        <div className="flex items-center gap-2">
          <button type="submit" className={btnPrimaryClass} disabled={submitting}>
            {submitting ? "Sending..." : "Create announcement"}
          </button>
          <button type="button" className={btnSecondaryClass} onClick={resetForm}>
            Reset
          </button>
        </div>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">All announcements</h3>
        {loading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable columns={columns} rows={rows} rowKey={(r) => r.id} emptyText="No announcements yet." />
        )}
      </div>
    </div>
  );
}
