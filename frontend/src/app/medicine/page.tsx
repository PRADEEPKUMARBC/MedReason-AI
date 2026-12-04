"use client";

import { useState, type FormEvent } from "react";
import { AlertTriangle, ExternalLink, Pill, Search } from "lucide-react";
import type { MedicineInfoResponse } from "@/types/api";

export default function MedicinePage() {
  const [name, setName] = useState("");
  const [country, setCountry] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<MedicineInfoResponse | null>(null);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const response = await fetch("/api/healthcare-agent/medicine-info", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          medicine_name: name.trim(),
          country: country.trim() || undefined,
        }),
      });
      const body = await response.json();
      if (!response.ok) throw new Error(body.message || "Medicine information could not be retrieved.");
      setResult(body as MedicineInfoResponse);
    } catch (caught) {
      setError(caught instanceof Error ? caught.message : "Medicine information is unavailable.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm font-semibold text-teal-700">Educational reference</p>
        <h1 className="mt-1 text-3xl font-semibold">Medicine Information</h1>
        <p className="mt-2 max-w-3xl text-sm leading-6 text-slate-600">
          Browse general information for supported medicines. This does not select medication or provide an individual dose.
        </p>
      </div>

      <form onSubmit={submit} className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
        <div className="grid gap-4 md:grid-cols-[minmax(0,1fr)_220px_auto] md:items-end">
          <label className="text-sm font-medium text-slate-700">
            Medicine name
            <input
              required
              value={name}
              onChange={(event) => setName(event.target.value)}
              placeholder="For example, paracetamol"
              className="mt-2 w-full rounded-xl border border-slate-300 px-4 py-3"
            />
          </label>
          <label className="text-sm font-medium text-slate-700">
            Country (optional)
            <input
              value={country}
              onChange={(event) => setCountry(event.target.value)}
              placeholder="India"
              className="mt-2 w-full rounded-xl border border-slate-300 px-4 py-3"
            />
          </label>
          <button
            type="submit"
            disabled={loading || !name.trim()}
            className="inline-flex h-12 items-center justify-center gap-2 rounded-xl bg-teal-700 px-5 text-sm font-semibold text-white disabled:opacity-50"
          >
            <Search className="h-4 w-4" /> {loading ? "Checking..." : "Look up"}
          </button>
        </div>
      </form>

      {error && <div role="alert" className="rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-800">{error}</div>}

      {result && (
        result.status === "unsupported" ? (
          <section className="rounded-2xl border border-amber-200 bg-amber-50 p-6">
            <h2 className="text-lg font-semibold text-amber-950">Verified entry unavailable</h2>
            <p className="mt-2 text-sm text-amber-900">
              No local verified medicine entry was found for {result.generic_name}. Consult a pharmacist or clinician and official medicine information.
            </p>
          </section>
        ) : (
          <div className="grid gap-5 lg:grid-cols-2">
            <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
              <div className="flex items-start gap-3">
                <span className="grid h-10 w-10 place-items-center rounded-xl bg-teal-50 text-teal-700"><Pill className="h-5 w-5" /></span>
                <div>
                  <p className="text-xs font-semibold uppercase tracking-wide text-teal-700">{result.category}</p>
                  <h2 className="mt-1 text-2xl font-semibold">{result.generic_name}</h2>
                </div>
              </div>
              <div className="mt-5 space-y-5 text-sm leading-6 text-slate-700">
                <div><h3 className="font-semibold text-slate-950">General uses</h3><ul className="mt-1 list-disc pl-5">{result.general_uses.map((item) => <li key={item}>{item}</li>)}</ul></div>
                <div><h3 className="font-semibold text-slate-950">How it generally works</h3><p className="mt-1">{result.mechanism}</p></div>
                <div><h3 className="font-semibold text-slate-950">Prescription status</h3><p className="mt-1">{result.prescription_status}</p></div>
              </div>
            </section>
            <section className="space-y-5">
              <div className="rounded-2xl border border-slate-200 bg-white p-6">
                <h3 className="font-semibold">Side effects</h3>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-slate-700">{result.common_side_effects.map((item) => <li key={item}>{item}</li>)}</ul>
              </div>
              <div className="rounded-2xl border border-amber-200 bg-amber-50 p-6">
                <div className="flex items-center gap-2 text-amber-950"><AlertTriangle className="h-5 w-5" /><h3 className="font-semibold">Precautions</h3></div>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-amber-900">{result.precautions.map((item) => <li key={item}>{item}</li>)}</ul>
              </div>
              <div className="rounded-2xl border border-slate-200 bg-white p-6">
                <h3 className="font-semibold">Interactions</h3>
                <ul className="mt-2 list-disc space-y-1 pl-5 text-sm leading-6 text-slate-700">{result.interactions.map((item) => <li key={item}>{item}</li>)}</ul>
              </div>
            </section>
            <section className="rounded-2xl border border-slate-200 bg-white p-6 lg:col-span-2">
              <h3 className="font-semibold">Official references</h3>
              <ul className="mt-3 space-y-2 text-sm">
                {result.sources.map((source) => (
                  <li key={source.url}>
                    <a href={source.url} target="_blank" rel="noreferrer" className="inline-flex items-center gap-2 text-teal-700 underline">
                      {source.publisher}: {source.title} <ExternalLink className="h-3 w-3" />
                    </a>
                  </li>
                ))}
              </ul>
              <p className="mt-4 text-sm leading-6 text-slate-600">{result.safety_notice}</p>
            </section>
          </div>
        )
      )}
    </div>
  );
}
