import { NavLink, useNavigate } from "react-router-dom";
import { useAuth } from "../../context/AuthContext";

const COMMON_NAV_ITEMS = [{ to: "", label: "Dashboard", end: true }];
const ADMIN_NAV_ITEMS = [
  { to: "", label: "Dashboard", end: true },
  { to: "students", label: "Students" },
  { to: "faculty", label: "Faculty" },
  { to: "courses", label: "Courses" },
  { to: "announcements", label: "Announcements" },
];
const STUDENT_FACULTY_NAV_ITEMS = [
  { to: "", label: "Dashboard", end: true },
  { to: "attendance", label: "Attendance" },
  { to: "marks", label: "Marks" },
  { to: "assignments", label: "Assignments" },
  { to: "timetable", label: "Timetable" },
  { to: "courses", label: "Courses" },
];

/**
 * Left navigation for the CMS portal. Closes mobile drawer on navigate.
 */
export default function PortalSidebar({ basePath, mobileOpen, onNavigate }) {
  const { logout, user } = useAuth();
  const navigate = useNavigate();

  const linkClass = ({ isActive }) =>
    [
      "block rounded-md px-3 py-2 text-sm font-medium transition-colors",
      isActive
        ? "bg-blue-600 text-white dark:bg-blue-600"
        : "text-slate-700 hover:bg-slate-100 dark:text-slate-200 dark:hover:bg-slate-800",
    ].join(" ");

  return (
    <>
      {/* Mobile overlay */}
      <div
        className={`fixed inset-0 z-40 bg-slate-900/50 transition-opacity lg:hidden ${
          mobileOpen ? "opacity-100" : "pointer-events-none opacity-0"
        }`}
        aria-hidden={!mobileOpen}
        onClick={onNavigate}
      />

      <aside
        className={`fixed inset-y-0 left-0 z-50 flex w-64 flex-col border-r border-slate-200 bg-white transition-transform dark:border-slate-800 dark:bg-slate-900 lg:static lg:z-auto lg:translate-x-0 ${
          mobileOpen ? "translate-x-0 shadow-xl" : "-translate-x-full lg:translate-x-0"
        }`}
      >
        <div className="flex h-14 shrink-0 items-center border-b border-slate-200 px-4 dark:border-slate-800 lg:h-16">
          <span className="text-sm font-semibold tracking-tight text-slate-500 dark:text-slate-400">
            Menu
          </span>
        </div>

        <nav className="flex-1 space-y-0.5 overflow-y-auto p-3" aria-label="Portal navigation">
          {(user?.role === "admin" ? ADMIN_NAV_ITEMS : STUDENT_FACULTY_NAV_ITEMS).map(
            ({ to, label, end }) => (
              <NavLink
                key={to || "dashboard"}
                to={to ? `${basePath}/${to}` : basePath}
                end={end}
                onClick={onNavigate}
                className={linkClass}
              >
                {label}
              </NavLink>
            )
          )}
        </nav>

        <div className="border-t border-slate-200 p-3 dark:border-slate-800">
          <button
            type="button"
            onClick={() => {
              logout();
              onNavigate?.();
              navigate("/login", { replace: true });
            }}
            className="w-full rounded-md px-3 py-2 text-left text-sm font-medium text-red-700 transition-colors hover:bg-red-50 dark:text-red-400 dark:hover:bg-red-950/50"
          >
            Logout
          </button>
        </div>
      </aside>
    </>
  );
}
