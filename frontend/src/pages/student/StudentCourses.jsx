import { useCallback, useEffect, useState } from "react";
import { useAuth } from "../../context/AuthContext";
import RecordTable from "../../components/modules/RecordTable";
import api from "../../services/api";

export default function StudentCourses() {
  const { user } = useAuth();
  const [semesters, setSemesters] = useState([]);
  const [selectedSemester, setSelectedSemester] = useState(null);
  const [courses, setCourses] = useState([]);
  const [registrations, setRegistrations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  const loadSemesters = useCallback(async () => {
    try {
      const { data } = await api.get("/semesters");
      setSemesters(Array.isArray(data) ? data : []);
      if (data && data.length > 0) {
        setSelectedSemester(data[0].id);
      }
    } catch {
      setSemesters([]);
    }
  }, []);

  const loadCourses = useCallback(async () => {
    if (!selectedSemester) return;
    setLoading(true);
    setError("");
    try {
      const [coursesResp, personalResp] = await Promise.all([
        api.get("/courses"),
        api.get("/registrations", {
          params: { student_username: user?.username, semester_id: selectedSemester },
        }),
      ]);

      const allCourses = Array.isArray(coursesResp.data) ? coursesResp.data : [];
      const registered = Array.isArray(personalResp.data) ? personalResp.data : [];
      setRegistrations(registered);

      setCourses(
        allCourses.map((c) => ({
          ...c,
          isRegistered: registered.some((r) => r.course_id === c.course_id),
        }))
      );
    } catch (err) {
      setError(err.response?.data?.error || "Could not load courses.");
      setCourses([]);
    } finally {
      setLoading(false);
    }
  }, [selectedSemester, user?.username]);

  useEffect(() => {
    loadSemesters();
  }, [loadSemesters]);

  useEffect(() => {
    if (selectedSemester) loadCourses();
  }, [selectedSemester, loadCourses]);

  const register = async (course) => {
    setError("");
    setMessage("");
    try {
      await api.post("/registrations", {
        student_username: user?.username,
        course_id: course.course_id,
        semester_id: selectedSemester,
      });
      setMessage(`Registered for ${course.course_id} successfully.`);
      return loadCourses();
    } catch (err) {
      setError(err.response?.data?.error || "Could not register course.");
    }
  };

  const unregister = async (course) => {
    setError("");
    setMessage("");
    try {
      const registration = registrations.find((r) => r.course_id === course.course_id);
      if (!registration) {
        setError("No registration found to remove.");
        return;
      }
      await api.delete(`/registrations/${registration.id}`);
      setMessage(`Unregistered from ${course.course_id} successfully.`);
      return loadCourses();
    } catch (err) {
      setError(err.response?.data?.error || "Could not unregister course.");
    }
  };

  const columns = [
    { key: "course_id", label: "Course ID" },
    { key: "name", label: "Course Name" },
    { key: "faculty_name", label: "Faculty" },
    {
      key: "status",
      label: "Enrollment",
      render: (row) => (
        <button
          className={`rounded-lg px-3 py-1 text-xs font-semibold ${row.isRegistered ? "bg-red-600 text-white hover:bg-red-700" : "bg-green-600 text-white hover:bg-green-700"}`}
          onClick={() => (row.isRegistered ? unregister(row) : register(row))}
        >
          {row.isRegistered ? "Unregister" : "Register"}
        </button>
      ),
    },
  ];

  return (
    <div className="space-y-4">
      <div>
        <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">Course Registration</h2>
        <p className="mt-1 text-sm text-slate-600 dark:text-slate-400">
          Choose a semester and register/unregister courses.
        </p>
      </div>

      <div className="grid gap-3 sm:grid-cols-2">
        <label className="block text-sm font-medium text-slate-700 dark:text-slate-300">
          Semester
          <select
            value={selectedSemester || ""}
            onChange={(e) => setSelectedSemester(Number(e.target.value))}
            className="mt-1 block w-full rounded-md border-slate-300 bg-white text-sm shadow-sm focus:border-indigo-500 focus:ring-indigo-500 dark:border-slate-700 dark:bg-slate-800 dark:text-slate-100"
          >
            {semesters.map((sem) => (
              <option key={sem.id} value={sem.id}>
                {sem.term} {sem.year} ({sem.academic_year})
              </option>
            ))}
          </select>
        </label>
      </div>

      {message && <p className="text-sm text-green-700 dark:text-green-300">{message}</p>}
      {error && <p className="text-sm text-red-700 dark:text-red-300">{error}</p>}

      {loading ? (
        <p className="text-sm text-slate-600 dark:text-slate-400">Loading…</p>
      ) : (
        <RecordTable columns={columns} rows={courses} rowKey={(r) => r.id} emptyText="No courses available." />
      )}
    </div>
  );
}
