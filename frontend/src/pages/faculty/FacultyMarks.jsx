import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  inputClass,
  labelClass,
} from "../../components/modules/formStyles";
import { useAuth } from "../../context/AuthContext";
import api from "../../services/api";

const emptyForm = () => ({
  course: "",
  student_username: "",
  score: "",
  max_score: "100",
});

export default function FacultyMarks() {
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
      const { data } = await api.get("/marks");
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
    const score = Number(form.score);
    const maxScore = Number(form.max_score);
    if (Number.isNaN(score) || Number.isNaN(maxScore) || maxScore <= 0) {
      setError("Enter valid numbers; max score must be greater than 0.");
      return;
    }
    if (score < 0 || score > maxScore) {
      setError("Score should be between 0 and max score.");
      return;
    }
    setSubmitting(true);
    try {
      await api.post("/marks", {
        course: form.course.trim(),
        student_username: form.student_username.trim(),
        score,
        max_score: maxScore,
        marked_by: user.username,
      });
      setSuccess("Marks saved.");
      setForm(emptyForm());
      await loadList();
    } catch (err) {
      setError(err.response?.data?.error || "Could not save marks.");
    } finally {
      setSubmitting(false);
    }
  };

  const columns = [
    { key: "course", label: "Course", nowrap: true },
    { key: "student_username", label: "Student", nowrap: true },
    {
      key: "score",
      label: "Score",
      nowrap: true,
      render: (r) => `${r.score} / ${r.max_score}`,
    },
    { key: "marked_by", label: "Graded by", nowrap: true },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
          Upload marks
        </h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Add a grade for a student in a course.
        </p>
      </div>

      <form
        onSubmit={onSubmit}
        className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900"
      >
        <div className="grid gap-4 sm:grid-cols-2">
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="mk-course">
              Course
            </label>
            <input
              id="mk-course"
              required
              value={form.course}
              onChange={(e) => setForm((f) => ({ ...f, course: e.target.value }))}
              className={inputClass}
              placeholder="e.g. CS101"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="mk-student">
              Student username
            </label>
            <input
              id="mk-student"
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
            <label className={labelClass} htmlFor="mk-score">
              Score
            </label>
            <input
              id="mk-score"
              type="number"
              step="0.01"
              min="0"
              required
              value={form.score}
              onChange={(e) => setForm((f) => ({ ...f, score: e.target.value }))}
              className={inputClass}
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="mk-max">
              Max score
            </label>
            <input
              id="mk-max"
              type="number"
              step="0.01"
              min="0.01"
              required
              value={form.max_score}
              onChange={(e) => setForm((f) => ({ ...f, max_score: e.target.value }))}
              className={inputClass}
            />
          </div>
        </div>
        {error && (
          <p className="text-sm text-red-600 dark:text-red-400">{error}</p>
        )}
        {success && (
          <p className="text-sm text-green-700 dark:text-green-400">{success}</p>
        )}
        <button type="submit" disabled={submitting} className={btnPrimaryClass}>
          {submitting ? "Saving…" : "Save marks"}
        </button>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">
          All marks
        </h3>
        {listLoading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable columns={columns} rows={rows} emptyText="No marks yet." />
        )}
      </div>
    </div>
  );
}
