import { Link, useOutletContext } from "react-router-dom";

/** Temporary page until each module is implemented. */
export default function ModulePlaceholder({ title }) {
  const { basePath } = useOutletContext();
  return (
    <div className="rounded-lg border border-slate-200 bg-white p-6 shadow-sm dark:border-slate-800 dark:bg-slate-900">
      <h2 className="text-lg font-semibold text-slate-900 dark:text-slate-100">{title}</h2>
      <p className="mt-2 text-sm text-slate-600 dark:text-slate-400">
        This section will be implemented next. Navigation and layout are ready.
      </p>
      <Link
        to={basePath}
        className="mt-4 inline-block text-sm font-medium text-blue-600 hover:text-blue-700 dark:text-blue-400 dark:hover:text-blue-300"
      >
        ← Back to dashboard
      </Link>
    </div>
  );
}
