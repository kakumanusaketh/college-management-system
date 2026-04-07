export default function Footer() {
  return (
    <footer className="mt-20 border-t border-slate-200/70 bg-white/70">
      <div className="mx-auto max-w-7xl px-4 py-6 text-center text-sm text-slate-600 md:px-8">
        Copyright {new Date().getFullYear()} CollegeFlow. Built for college project submission.
      </div>
    </footer>
  );
}
