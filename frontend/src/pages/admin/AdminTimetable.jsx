import { useCallback, useEffect, useState } from "react";
import RecordTable from "../../components/modules/RecordTable";
import {
  btnPrimaryClass,
  inputClass,
  labelClass,
  selectClass,
} from "../../components/modules/formStyles";
import api from "../../services/api";

const DAYS = [
  "Monday",
  "Tuesday",
  "Wednesday",
  "Thursday",
  "Friday",
  "Saturday",
];

const emptyForm = () => ({
  day: "Monday",
  time_slot: "",
  course: "",
  room: "",
  faculty_username: "faculty",
});

export default function AdminTimetable() {
  const [form, setForm] = useState(emptyForm);
  const [rows, setRows] = useState([]);
  const [listLoading, setListLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState("");
  const [success, setSuccess] = useState("");

  const loadList = useCallback(async () => {
    setListLoading(true);
    try {
      const { data } = await api.get("/timetable");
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
    setSubmitting(true);
    try {
      await api.post("/timetable", {
        day: form.day.trim(),
        time_slot: form.time_slot.trim(),
        course: form.course.trim(),
        room: form.room.trim(),
        faculty_username: form.faculty_username.trim(),
      });
      setSuccess("Timetable entry added.");
      setForm(emptyForm());
      await loadList();
    } catch (err) {
      setError(err.response?.data?.error || "Could not add entry.");
    } finally {
      setSubmitting(false);
    }
  };

  const columns = [
    { key: "day", label: "Day", nowrap: true },
    { key: "time_slot", label: "Time", nowrap: true },
    { key: "course", label: "Course", nowrap: true },
    { key: "room", label: "Room", nowrap: true },
    { key: "faculty_username", label: "Faculty", nowrap: true },
  ];

  return (
    <div className="space-y-8">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">
          Timetable
        </h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Add slots below; the full schedule is shown in the table.
        </p>
      </div>

      <form
        onSubmit={onSubmit}
        className="space-y-4 rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900"
      >
        <div className="grid gap-4 sm:grid-cols-2">
          <div>
            <label className={labelClass} htmlFor="tt-day">
              Day
            </label>
            <select
              id="tt-day"
              value={form.day}
              onChange={(e) => setForm((f) => ({ ...f, day: e.target.value }))}
              className={selectClass}
            >
              {DAYS.map((d) => (
                <option key={d} value={d}>
                  {d}
                </option>
              ))}
            </select>
          </div>
          <div>
            <label className={labelClass} htmlFor="tt-slot">
              Time slot
            </label>
            <input
              id="tt-slot"
              required
              value={form.time_slot}
              onChange={(e) => setForm((f) => ({ ...f, time_slot: e.target.value }))}
              className={inputClass}
              placeholder="e.g. 09:00-10:00"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="tt-course">
              Course
            </label>
            <input
              id="tt-course"
              required
              value={form.course}
              onChange={(e) => setForm((f) => ({ ...f, course: e.target.value }))}
              className={inputClass}
              placeholder="e.g. CS101"
            />
          </div>
          <div>
            <label className={labelClass} htmlFor="tt-room">
              Room
            </label>
            <input
              id="tt-room"
              required
              value={form.room}
              onChange={(e) => setForm((f) => ({ ...f, room: e.target.value }))}
              className={inputClass}
              placeholder="e.g. A-101"
            />
          </div>
          <div className="sm:col-span-2">
            <label className={labelClass} htmlFor="tt-faculty">
              Faculty username
            </label>
            <input
              id="tt-faculty"
              required
              value={form.faculty_username}
              onChange={(e) =>
                setForm((f) => ({ ...f, faculty_username: e.target.value }))
              }
              className={inputClass}
              placeholder="faculty"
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
          {submitting ? "Saving…" : "Add entry"}
        </button>
      </form>

      <div>
        <h3 className="mb-3 text-base font-semibold text-slate-900 dark:text-slate-100">
          Current timetable
        </h3>
        {listLoading ? (
          <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
        ) : (
          <RecordTable
            columns={columns}
            rows={rows}
            emptyText="No timetable entries yet."
          />
        )}
      </div>
    </div>
  );
}
