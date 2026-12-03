import Link from "next/link";

export default function NotFound() {
  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-8 text-center">
      <h1 className="text-2xl font-semibold">Page not found</h1>
      <Link href="/" className="mt-5 inline-flex rounded-xl bg-teal-700 px-5 py-3 text-sm font-semibold text-white">Return to dashboard</Link>
    </section>
  );
}
