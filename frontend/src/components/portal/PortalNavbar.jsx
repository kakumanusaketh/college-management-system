import { useAuth } from "../../context/AuthContext";
import { useTheme } from "../../context/ThemeContext";

/**
 * Top bar: portal title, theme toggle, signed-in user.
 */
export default function PortalNavbar({ onMenuClick }) {
  const { user } = useAuth();
  const { mode, toggleTheme } = useTheme();

  const roleLabel =
    user?.role === "faculty"
      ? "Faculty"
      : user?.role === "admin"
        ? "Admin"
        : user?.role === "student"
          ? "Student"
          : user?.role || "";

  return (
    <header className="sticky top-0 z-30 flex h-14 shrink-0 items-center gap-3 border-b border-slate-200 bg-white px-4 dark:border-slate-800 dark:bg-slate-900 lg:h-16 lg:px-6">
      <button
        type="button"
        onClick={onMenuClick}
        className="inline-flex h-10 w-10 items-center justify-center rounded-md border border-slate-200 text-slate-700 lg:hidden dark:border-slate-700 dark:text-slate-200"
        aria-label="Open menu"
      >
        <svg className="h-5 w-5" fill="none" viewBox="0 0 24 24" stroke="currentColor">
          <path
            strokeLinecap="round"
            strokeLinejoin="round"
            strokeWidth={2}
            d="M4 6h16M4 12h16M4 18h16"
          />
        </svg>
      </button>

      <h1 className="min-w-0 flex-1 truncate text-base font-semibold text-slate-900 dark:text-slate-100 md:text-lg">
        CMS Portal
      </h1>

      <button
        type="button"
        onClick={toggleTheme}
        className="shrink-0 rounded-md border border-slate-200 bg-slate-50 px-3 py-1.5 text-xs font-medium text-slate-700 md:text-sm dark:border-slate-600 dark:bg-slate-800 dark:text-slate-200"
      >
        {mode === "dark" ? "Light" : "Dark"}
      </button>

      <div className="hidden shrink-0 text-right sm:block">
        <p className="truncate text-sm font-medium text-slate-900 dark:text-slate-100">
          {user?.display_name || user?.username}
        </p>
        <p className="text-xs text-slate-500 dark:text-slate-400">{roleLabel}</p>
      </div>

      <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-full bg-blue-100 text-xs font-semibold text-blue-800 sm:hidden dark:bg-blue-950 dark:text-blue-200">
        {(user?.display_name || user?.username || "?").charAt(0).toUpperCase()}
      </div>
    </header>
  );
}
