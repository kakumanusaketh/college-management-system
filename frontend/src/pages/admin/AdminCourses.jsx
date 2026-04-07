import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  btnSecondaryClass,
  inputClass,
  labelClass,
  selectClass,
} from "../../components/modules/formStyles";
import api from "../../services/api";

const emptyForm = { course_id: "", name: "", faculty_id: "" };

export default function AdminCourses() {
  const [rows, setRows] = useState([]);
  const [facultyOptions, setFacultyOptions] = useState([]);
  const [loading, setLoading] = useState(true);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const loadCourses = useCallback(async () => {
    setLoading(true);
    try {
      const { data } = await api.get("/courses");
      setRows(Array.isArray(data) ? data : []);
    } catch {
      setRows([]);
      setError("Failed to load courses.");
    } finally {
      setLoading(false);
    }
  }, []);

  const loadFaculty = useCallback(async () => {
    try {
      const { data } = await api.get("/faculty");
      setFacultyOptions(Array.isArray(data) ? data : []);
    } catch {
      setFacultyOptions([]);
    }
  }, []);

  useEffect(() => {
    loadFaculty();
    loadCourses();
  }, [loadCourses, loadFaculty]);

  const resetForm = () => {
    setForm(emptyForm);
    setEditingId(null);
    setError("");
    setSuccess("");
  };

  const submit = async (e) => {
    e.preventDefault();
    setError("");
    setSuccess("");

    const course_id = (form.course_id || "").trim();
    const name = (form.name || "").trim();
    const faculty_id = form.faculty_id || "";

    if (!course_id || !name) {
      setError("Course ID and name are required.");
      return;
    }

    setSubmitting(true);
    try {
      const payload = {
        course_id,
        name,
        faculty_id: faculty_id || null,
      };
      if (editingId) {
        await api.put(`/courses/${editingId}`, payload);
        setSuccess("Course updated.");
      } else {
        await api.post("/courses", payload);
        setSuccess("Course added.");
      }
      resetForm();
      await loadCourses();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to save course.");
    } finally {
      setSubmitting(false);
    }
  };

  const remove = async (id) => {
    if (!window.confirm("Delete this course?")) return;
    try {
      await api.delete(`/courses/${id}`);
      setSuccess("Course deleted.");
      if (editingId === id) resetForm();
      await loadCourses();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to delete course.");
    }
  };

  const onRowClick = (row) => {
    setEditingId(row.id);
    setForm({
      course_id: row.course_id || "",
      name: row.name || "",
      faculty_id: row.faculty_id ? String(row.faculty_id) : "",
    });
    setError("");
    setSuccess("");
  };

  const columns = [
    { key: "id", label: "Database ID", nowrap: true },
    { key: "course_id", label: "Course ID" },
    { key: "name", label: "Course Name" },
    { key: "faculty_name", label: "Faculty Assigned" },
    {
      key: "actions",
      label: "Actions",
      nowrap: true,
      render: (row) => (
        <div className="flex gap-2">
          <button
            className={btnSecondaryClass}
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              onRowClick(row);
            }}
          >
            Edit
          </button>
          <button
            className="rounded-lg bg-red-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-red-700"
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              remove(row.id);
            }}
          >
            Delete
          </button>
        </div>
      ),
    },
  ];

  return (
    <div className="space-y-6">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Courses</h2>
        <p className="text-sm text-slate-600 dark:text-slate-400">
          Manage courses. Choose faculty assignment from the dropdown.
        </p>
      </div>

      <form onSubmit={submit} className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label className={labelClass} htmlFor="course-course-id">Course ID</label>
            <input
              id="course-course-id"
              className={inputClass}
              value={form.course_id}
              onChange={(e) => setForm((f) => ({ ...f, course_id: e.target.value }))}
              placeholder="e.g. CS101"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="course-name">Course Name</label>
            <input
              id="course-name"
              className={inputClass}
              value={form.name}
              onChange={(e) => setForm((f) => ({ ...f, name: e.target.value }))}
              placeholder="Intro to Computer Science"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="course-faculty">Faculty Assigned</label>
            <select
              id="course-faculty"
              className={selectClass}
              value={form.faculty_id}
              onChange={(e) => setForm((f) => ({ ...f, faculty_id: e.target.value }))}
            >
              <option value="">Unassigned</option>
              {facultyOptions.map((fac) => (
                <option key={fac.id} value={fac.id}>
                  {fac.name} ({fac.email})
                </option>
              ))}
            </select>
          </div>
        </div>

        {error && <p className="text-sm text-red-600 dark:text-red-400">{error}</p>}
        {success && <p className="text-sm text-green-700 dark:text-green-400">{success}</p>}

        <div className="flex items-center gap-2">
          <button type="submit" className={btnPrimaryClass} disabled={submitting}>
            {editingId ? "Save changes" : "Add course"}
          </button>
          {editingId && (
            <button type="button" className={btnSecondaryClass} onClick={resetForm}>
              Cancel
            </button>
          )}
        </div>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">Course list</h3>
        {loading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable columns={columns} rows={rows} rowKey={(r) => r.id} emptyText="No courses yet." />
        )}
      </div>
    </div>
  );
}
