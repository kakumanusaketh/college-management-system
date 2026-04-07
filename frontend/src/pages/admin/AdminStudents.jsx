import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  btnSecondaryClass,
  inputClass,
  labelClass,
} from "../../components/modules/formStyles";
import api from "../../services/api";

const emptyForm = { name: "", email: "", username: "", age: "", mobile: "", address: "", password: "" };

export default function AdminStudents() {
  const [rows, setRows] = useState([]);
  const [loading, setLoading] = useState(true);
  const [form, setForm] = useState(emptyForm);
  const [editingId, setEditingId] = useState(null);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const loadStudents = useCallback(async () => {
    setLoading(true);
    try {
      const { data } = await api.get("/students");
      setRows(Array.isArray(data) ? data : []);
    } catch {
      setRows([]);
      setError("Failed to load students.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadStudents();
  }, [loadStudents]);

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

    const name = (form.name || "").trim();
    const email = (form.email || "").trim();
    const username = (form.username || "").trim();
    const age = form.age || "";
    const mobile = (form.mobile || "").trim();
    const address = (form.address || "").trim();
    const password = (form.password || "").trim();

    if (!name || !email || !username || (!editingId && !password)) {
      setError("Name, email, username and password (for new users) are required.");
      return;
    }

    setSubmitting(true);
    try {
      const payload = { name, email, username, age, mobile, address };
      if (password) payload.password = password;
      if (editingId) {
        await api.put(`/students/${editingId}`, payload);
        setSuccess("Student updated.");
      } else {
        await api.post("/students", payload);
        setSuccess("Student added.");
      }
      resetForm();
      await loadStudents();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to save student.");
    } finally {
      setSubmitting(false);
    }
  };

  const remove = async (id) => {
    if (!window.confirm("Delete this student?")) return;
    try {
      await api.delete(`/students/${id}`);
      setSuccess("Student deleted.");
      if (editingId === id) {
        resetForm();
      }
      await loadStudents();
    } catch (err) {
      setError(err.response?.data?.error || "Failed to delete student.");
    }
  };

  const onRowClick = (row) => {
    setEditingId(row.id);
    setForm({
      name: row.name || "",
      email: row.email || "",
      username: row.username || "",
      age: row.age || "",
      mobile: row.mobile || "",
      address: row.address || "",
      password: "",
    });
    setError("");
    setSuccess("");
  };

  const columns = [
    { key: "id", label: "ID", nowrap: true },
    { key: "name", label: "Name" },
    { key: "email", label: "Email" },
    { key: "username", label: "Username" },
    { key: "age", label: "Age" },
    { key: "mobile", label: "Mobile" },
    { key: "address", label: "Address" },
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
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Students</h2>
        <p className="text-sm text-slate-600 dark:text-slate-400">
          Manage student records. Click a row to edit, or use the form to add a new student.
        </p>
      </div>

      <form onSubmit={submit} className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label className={labelClass} htmlFor="student-name">Name</label>
            <input
              id="student-name"
              className={inputClass}
              value={form.name}
              onChange={(e) => setForm((f) => ({ ...f, name: e.target.value }))}
              placeholder="Student name"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="student-email">Email</label>
            <input
              id="student-email"
              type="email"
              className={inputClass}
              value={form.email}
              onChange={(e) => setForm((f) => ({ ...f, email: e.target.value }))}
              placeholder="email@example.com"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="student-username">Username</label>
            <input
              id="student-username"
              className={inputClass}
              value={form.username}
              onChange={(e) => setForm((f) => ({ ...f, username: e.target.value }))}
              placeholder="login username"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="student-age">Age</label>
            <input
              id="student-age"
              type="number"
              className={inputClass}
              value={form.age}
              onChange={(e) => setForm((f) => ({ ...f, age: e.target.value }))}
              placeholder="Age"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="student-mobile">Mobile</label>
            <input
              id="student-mobile"
              className={inputClass}
              value={form.mobile}
              onChange={(e) => setForm((f) => ({ ...f, mobile: e.target.value }))}
              placeholder="Mobile number"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="student-address">Address</label>
            <input
              id="student-address"
              className={inputClass}
              value={form.address}
              onChange={(e) => setForm((f) => ({ ...f, address: e.target.value }))}
              placeholder="Address"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="student-password">Password</label>
            <input
              id="student-password"
              type="password"
              className={inputClass}
              value={form.password}
              onChange={(e) => setForm((f) => ({ ...f, password: e.target.value }))}
              placeholder="Password"
            />
          </div>
        </div>

        {error && <p className="text-sm text-red-600 dark:text-red-400">{error}</p>}
        {success && <p className="text-sm text-green-700 dark:text-green-400">{success}</p>}

        <div className="flex items-center gap-2">
          <button type="submit" className={btnPrimaryClass} disabled={submitting}>
            {editingId ? "Save changes" : "Add student"}
          </button>
          {editingId && (
            <button type="button" className={btnSecondaryClass} onClick={resetForm}>
              Cancel
            </button>
          )}
        </div>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">Student list</h3>
        {loading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable
            columns={columns}
            rows={rows}
            rowKey={(r) => r.id}
            emptyText="No students found."
          />
        )}
      </div>
    </div>
  );
}
