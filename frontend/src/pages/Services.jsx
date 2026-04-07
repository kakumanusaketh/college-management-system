const services = [
  "Student admission and profile lifecycle",
  "Class and attendance record management",
  "Academic and contact detail tracking",
  "Secure role-ready architecture for expansion",
];

export default function Services() {
  return (
    <section className="space-y-6">
      <h1 className="text-3xl font-bold text-slate-900">Services</h1>
      <div className="grid gap-4 md:grid-cols-2">
        {services.map((service) => (
          <div
            key={service}
            className="rounded-2xl border border-slate-200 bg-white p-5 text-slate-700 transition hover:border-brand-300 hover:shadow-md"
          >
            {service}
          </div>
        ))}
      </div>
    </section>
  );
}
