import { Link } from "react-router-dom";

const features = [
  { title: "Student Records", desc: "Admissions and profiles in one place, always up to date." },
  { title: "Attendance & Academics", desc: "Track attendance and academic details with clarity." },
  { title: "Admin Automation", desc: "Simplify routine workflows and reduce paperwork." },
];

const testimonials = [
  { name: "Priya N", role: "Department Coordinator", text: "Clean UI, fast operations, and everything feels organized." },
  { name: "Rahul V", role: "Admin Officer", text: "The workflow is simple. Staff can learn it quickly." },
  { name: "Asha K", role: "HOD", text: "A professional platform that supports everyday campus needs." },
];

export default function Home() {
  return (
    <div className="space-y-16">
      <section className="relative overflow-hidden rounded-3xl bg-gradient-to-br from-brand-50 via-white to-white px-6 py-16 md:px-12">
        <div className="pointer-events-none absolute -right-16 -top-16 h-64 w-64 rounded-full bg-gradient-to-br from-purple-300 to-blue-300 blur-3xl" />
        <div className="pointer-events-none absolute -bottom-16 -left-16 h-64 w-64 rounded-full bg-gradient-to-br from-amber-200 to-pink-200 blur-3xl" />

        <div className="relative grid items-center gap-10 md:grid-cols-2">
          <div>
            <p className="mb-4 inline-flex items-center gap-2 rounded-full bg-white/80 px-4 py-1 text-xs font-semibold text-brand-700 shadow-sm ring-1 ring-slate-200/70">
              <span className="h-2 w-2 rounded-full bg-brand-600" />
              Modern College Operations
            </p>

            <h1 className="text-4xl font-bold leading-tight text-slate-900 md:text-5xl">
              Manage students with a{" "}
              <span className="bg-gradient-to-r from-brand-600 to-blue-600 bg-clip-text text-transparent">
                professional, fast UI
              </span>
              .
            </h1>

            <p className="mt-4 max-w-xl text-slate-600">
              A clean dashboard for student records and campus workflows. Designed to feel effortless on both mobile and desktop.
            </p>

            <div className="mt-8 flex flex-wrap gap-3">
              <Link
                to="/register"
                className="rounded-xl bg-gradient-to-r from-brand-600 to-blue-600 px-6 py-3 text-sm font-semibold text-white shadow-glow transition hover:opacity-95"
              >
                Get Started
              </Link>
              <Link
                to="/contact"
                className="rounded-xl border border-slate-300 bg-white/70 px-6 py-3 text-sm font-semibold text-slate-700 transition hover:border-brand-300 hover:bg-white"
              >
                Contact
              </Link>
            </div>

            <div className="mt-8 grid gap-3 sm:grid-cols-2">
              <div className="glass rounded-2xl p-4 ring-1 ring-white/60">
                <p className="text-sm font-semibold text-slate-800">Student Records</p>
                <p className="mt-1 text-sm text-slate-600">Add, update, and organize student information quickly.</p>
              </div>
              <div className="glass rounded-2xl p-4 ring-1 ring-white/60">
                <p className="text-sm font-semibold text-slate-800">Built for staff</p>
                <p className="mt-1 text-sm text-slate-600">A clean dashboard experience for everyday campus tasks.</p>
              </div>
            </div>
          </div>

          <div className="animate-float rounded-2xl bg-gradient-to-br from-purple-600 via-blue-600 to-pink-400 p-[1px]">
            <div className="rounded-2xl bg-white p-6 shadow-lg">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-semibold text-slate-900">Campus Overview</p>
                  <p className="text-xs text-slate-600">Student records dashboard</p>
                </div>
                <div className="flex gap-2">
                  <span className="h-2.5 w-2.5 rounded-full bg-emerald-500" />
                  <span className="h-2.5 w-2.5 rounded-full bg-blue-500" />
                  <span className="h-2.5 w-2.5 rounded-full bg-purple-500" />
                </div>
              </div>

              <div className="mt-5 grid grid-cols-3 gap-3">
                <div className="rounded-xl bg-brand-50 p-3 ring-1 ring-brand-100">
                  <p className="text-xs text-slate-600">Students</p>
                  <p className="mt-1 text-lg font-bold text-slate-900">124</p>
                </div>
                <div className="rounded-xl bg-blue-50 p-3 ring-1 ring-blue-100">
                  <p className="text-xs text-slate-600">Attendance</p>
                  <p className="mt-1 text-lg font-bold text-slate-900">92%</p>
                </div>
                <div className="rounded-xl bg-purple-50 p-3 ring-1 ring-purple-100">
                  <p className="text-xs text-slate-600">Reports</p>
                  <p className="mt-1 text-lg font-bold text-slate-900">8</p>
                </div>
              </div>

              <div className="mt-5 rounded-xl border border-slate-100 bg-white p-3">
                <div className="flex items-center justify-between">
                  <p className="text-xs font-semibold text-slate-700">Recent students</p>
                  <p className="text-xs text-slate-500">Last updated: today</p>
                </div>

                <div className="mt-3 space-y-2">
                  {[
                    { name: "Asha K", dept: "Computer Science", year: "2024" },
                    { name: "Rahul V", dept: "Information Tech", year: "2023" },
                    { name: "Priya N", dept: "Artificial Intelligence", year: "2022" },
                  ].map((row) => (
                    <div
                      key={row.name}
                      className="flex items-center justify-between rounded-lg bg-slate-50 px-3 py-2 transition hover:bg-slate-100"
                    >
                      <div>
                        <p className="text-sm font-semibold text-slate-900">{row.name}</p>
                        <p className="text-xs text-slate-600">{row.dept}</p>
                      </div>
                      <span className="rounded-lg bg-white px-2 py-1 text-xs font-semibold text-slate-700 ring-1 ring-slate-200">
                        {row.year}
                      </span>
                    </div>
                  ))}
                </div>
              </div>

              <div className="mt-5 flex items-center gap-2 text-xs text-slate-600">
                <span className="inline-block h-2 w-2 rounded-full bg-brand-600" />
                Smooth, responsive design with modern visuals.
              </div>
            </div>
          </div>
        </div>
      </section>

      <section>
        <h2 className="mb-8 text-3xl font-bold text-slate-900">Features</h2>
        <div className="grid gap-6 md:grid-cols-3">
          {features.map((feature) => (
            <article
              key={feature.title}
              className="group rounded-2xl border border-slate-200 bg-white p-6 shadow-sm transition hover:-translate-y-1 hover:shadow-xl"
            >
              <h3 className="text-lg font-semibold text-slate-800">{feature.title}</h3>
              <p className="mt-2 text-sm text-slate-600">{feature.desc}</p>
              <div className="mt-4 h-0.5 w-16 bg-gradient-to-r from-brand-600 to-blue-600 opacity-0 transition group-hover:opacity-100" />
            </article>
          ))}
        </div>
      </section>

      <section>
        <h2 className="mb-8 text-3xl font-bold text-slate-900">What teams say</h2>
        <div className="grid gap-6 md:grid-cols-3">
          {testimonials.map((item) => (
            <article
              key={item.name}
              className="glass rounded-2xl p-6 transition hover:-translate-y-0.5 hover:shadow-lg"
            >
              <p className="text-sm text-slate-700">"{item.text}"</p>
              <div className="mt-4">
                <div className="flex items-center gap-3">
                  <span className="inline-flex h-10 w-10 items-center justify-center rounded-xl bg-gradient-to-br from-brand-600 to-blue-600 text-sm font-bold text-white">
                    {item.name
                      .split(" ")
                      .slice(0, 2)
                      .map((n) => n[0])
                      .join("")}
                  </span>
                  <div>
                    <p className="text-sm font-semibold text-slate-900">{item.name}</p>
                    <p className="text-xs text-slate-600">{item.role}</p>
                  </div>
                </div>
              </div>
            </article>
          ))}
        </div>
      </section>
    </div>
  );
}
