"use client";

import Link from "next/link";
import { useEffect, useState } from "react";
import { AlertTriangle, CircleCheck } from "lucide-react";
import type { DiagnosisResponse } from "@/types/api";

type StoredResult =
  | { kind: "success"; response: DiagnosisResponse }
  | { kind: "error"; status: number; message: string };

export default function ResultsPage() {
  const [result, setResult] = useState<StoredResult | null>(null);
  const [loaded, setLoaded] = useState(false);

  useEffect(() => {
    const timer = window.setTimeout(() => {
      const stored = sessionStorage.getItem("medical-cdss-result");
      if (stored) {
        try {
          setResult(JSON.parse(stored) as StoredResult);
        } catch {
          setResult(null);
        }
      }
      setLoaded(true);
    }, 0);
    return () => window.clearTimeout(timer);
  }, []);

  if (!loaded) {
    return <p className="text-sm text-slate-500">Loading assessment result...</p>;
  }

  if (!result) {
    return (
      <section className="rounded-2xl border border-slate-200 bg-white p-8 text-center shadow-sm">
        <h1 className="text-2xl font-semibold">No assessment result</h1>
        <p className="mt-2 text-sm text-slate-600">Submit a new assessment to view its verified API response.</p>
        <Link href="/assessment" className="mt-5 inline-flex rounded-xl bg-teal-700 px-5 py-3 text-sm font-semibold text-white">
          Open assessment
        </Link>
      </section>
    );
  }

  if (result.kind === "error") {
    return (
      <section className="rounded-2xl border border-amber-200 bg-amber-50 p-6">
        <div className="flex items-start gap-3">
          <AlertTriangle className="mt-1 h-6 w-6 text-amber-700" />
          <div>
            <h1 className="text-xl font-semibold text-amber-950">
              {result.status === 503
                ? "Clinical analysis is currently unavailable"
                : "Assessment could not be completed"}
            </h1>
            <p className="mt-2 text-sm leading-6 text-amber-900">
              {result.status === 503
                ? "The required model checkpoint is not available."
                : result.message}
            </p>
            <p className="mt-3 text-sm text-amber-900">
              You can still access system information and project documentation.
            </p>
          </div>
        </div>
      </section>
    );
  }

  const response = result.response;
  return (
    <div className="space-y-5">
      <section className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm">
        <div className="flex items-start gap-3">
          <CircleCheck className="mt-1 h-6 w-6 text-teal-700" />
          <div>
            <p className="text-sm font-semibold text-teal-700">Verified API response</p>
            <h1 className="mt-1 text-2xl font-semibold">{response.diagnosis}</h1>
          </div>
        </div>
      </section>
      <div className="grid gap-5 lg:grid-cols-2">
        <section className="rounded-2xl border border-slate-200 bg-white p-5">
          <h2 className="font-semibold">Confidence</h2>
          <p className="mt-2 text-sm text-slate-700">{response.confidence}</p>
          <h2 className="mt-5 font-semibold">Differential diagnoses</h2>
          <ul className="mt-2 list-disc pl-5 text-sm text-slate-700">
            {response.differential_diagnoses.map((item) => <li key={item}>{item}</li>)}
          </ul>
        </section>
        <section className="rounded-2xl border border-slate-200 bg-white p-5">
          <h2 className="font-semibold">Reasoning</h2>
          <p className="mt-2 text-sm leading-6 text-slate-700">{response.reasoning}</p>
          <h2 className="mt-5 font-semibold">Treatment plan</h2>
          <p className="mt-2 text-sm leading-6 text-slate-700">{response.treatment_plan}</p>
        </section>
      </div>
      <section className="rounded-2xl border border-slate-200 bg-white p-5">
        <h2 className="font-semibold">Safety checks</h2>
        <pre className="mt-3 overflow-auto rounded-xl bg-slate-950 p-4 text-xs text-slate-100">
          {JSON.stringify(response.safety_checks, null, 2)}
        </pre>
        {response.citations.length > 0 && (
          <ul className="mt-4 list-disc pl-5 text-sm text-slate-700">
            {response.citations.map((citation) => <li key={citation}>{citation}</li>)}
          </ul>
        )}
      </section>
    </div>
  );
}
