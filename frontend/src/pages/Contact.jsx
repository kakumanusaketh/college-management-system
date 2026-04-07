import { useState } from "react";

export default function Contact() {
  const [submitted, setSubmitted] = useState(false);

  const onSubmit = (event) => {
    event.preventDefault();
    setSubmitted(true);
  };

  return (
    <section className="grid gap-6 md:grid-cols-2">
      <div>
        <h1 className="text-3xl font-bold text-slate-900">Contact Us</h1>
        <p className="mt-3 text-slate-600">
          Want a demo for your institution? Send your details and we will reach out.
        </p>
      </div>

      <form onSubmit={onSubmit} className="glass space-y-4 rounded-2xl p-6">
        <input
          required
          placeholder="Your Name"
          className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none transition focus:border-brand-500"
        />
        <input
          required
          type="email"
          placeholder="Your Email"
          className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none transition focus:border-brand-500"
        />
        <textarea
          required
          rows="4"
          placeholder="Message"
          className="w-full rounded-lg border border-slate-300 px-4 py-3 outline-none transition focus:border-brand-500"
        />
        <button
          type="submit"
          className="w-full rounded-lg bg-gradient-to-r from-purple-600 to-blue-600 px-4 py-3 font-semibold text-white transition hover:opacity-90"
        >
          Send Message
        </button>
        {submitted && <p className="text-sm text-emerald-600">Message sent successfully.</p>}
      </form>
    </section>
  );
}
