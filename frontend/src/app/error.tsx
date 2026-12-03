"use client";

export default function ErrorPage({ reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <section className="rounded-2xl border border-red-200 bg-red-50 p-6">
      <h1 className="text-xl font-semibold text-red-950">The page could not be rendered</h1>
      <button type="button" onClick={reset} className="mt-4 rounded-xl border border-red-300 px-4 py-2 text-sm font-semibold text-red-900">
        Try again
      </button>
    </section>
  );
}
