export default function AboutPage() {
  return (
    <div className="space-y-6">
      <div><p className="text-sm font-semibold text-teal-700">Safety and scope</p><h1 className="mt-1 text-3xl font-semibold">About Medical-CDSS</h1></div>
      <section className="grid gap-5 lg:grid-cols-2">
        <article className="rounded-2xl border border-slate-200 bg-white p-6">
          <h2 className="text-lg font-semibold">Project overview</h2>
          <p className="mt-3 text-sm leading-7 text-slate-600">Medical-CDSS combines FastAPI, Hugging Face Transformers, MedQA processing, clinical information extraction, and a Next.js research interface.</p>
        </article>
        <article className="rounded-2xl border border-slate-200 bg-white p-6">
          <h2 className="text-lg font-semibold">Technology stack</h2>
          <p className="mt-3 text-sm leading-7 text-slate-600">Python, FastAPI, Pydantic, PyTorch, Transformers, Next.js App Router, React, TypeScript, and Tailwind CSS.</p>
        </article>
        <article className="rounded-2xl border border-slate-200 bg-white p-6">
          <h2 className="text-lg font-semibold">Model limitations</h2>
          <p className="mt-3 text-sm leading-7 text-slate-600">GPT-2 fine-tuning is incomplete, the final checkpoint is absent, and no clinical accuracy or safety evaluation has been performed.</p>
        </article>
        <article className="rounded-2xl border border-slate-200 bg-white p-6">
          <h2 className="text-lg font-semibold">Dataset limitations</h2>
          <p className="mt-3 text-sm leading-7 text-slate-600">MedQA is an English-language medical question dataset and does not represent all real-world conditions or patient populations.</p>
        </article>
      </section>
      <section className="rounded-2xl border border-red-200 bg-red-50 p-6 text-sm leading-7 text-red-950">
        This is an experimental research and educational prototype. It is not a clinically validated medical device and must not be used as a substitute for professional medical judgment.
      </section>
    </div>
  );
}
