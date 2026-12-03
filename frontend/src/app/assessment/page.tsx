"use client";

import { useRouter } from "next/navigation";
import { useState, type FormEvent } from "react";
import { RotateCcw, Send } from "lucide-react";
import type { ApiError, PatientContextRequest } from "@/types/api";

export default function AssessmentPage() {
  const router = useRouter();
  const [payload, setPayload] = useState<PatientContextRequest>({
    age: 45,
    sex: "M",
    chief_complaint: "",
    symptoms: [],
    vital_signs: {},
    labs: {},
    allergies: [],
  });
  const [symptoms, setSymptoms] = useState("");
  const [allergies, setAllergies] = useState("");
  const [submitting, setSubmitting] = useState(false);
  const [error, setError] = useState<string | null>(null);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setSubmitting(true);
    setError(null);
    const cleaned: PatientContextRequest = {
      ...payload,
      chief_complaint: payload.chief_complaint.trim(),
      symptoms: symptoms.split(",").map((item) => item.trim()).filter(Boolean),
      allergies: allergies.split(",").map((item) => item.trim()).filter(Boolean),
    };

    try {
      const response = await fetch("/api/diagnose", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(cleaned),
      });
      const body = await response.json();
      if (!response.ok) {
        const apiError = body as ApiError;
        sessionStorage.setItem("medical-cdss-result", JSON.stringify({
          kind: "error",
          status: response.status,
          message: apiError.message,
        }));
      } else {
        sessionStorage.setItem("medical-cdss-result", JSON.stringify({ kind: "success", response: body }));
      }
      router.push("/results");
    } catch {
      setError("The assessment request could not be sent. Check that Next.js and FastAPI are running.");
    } finally {
      setSubmitting(false);
    }
  }

  function setVital(field: keyof PatientContextRequest["vital_signs"], value: string) {
    setPayload((current) => ({
      ...current,
      vital_signs: {
        ...current.vital_signs,
        [field]: value === "" ? undefined : Number(value),
      },
    }));
  }

  function setLab(field: keyof PatientContextRequest["labs"], value: string) {
    setPayload((current) => ({
      ...current,
      labs: {
        ...current.labs,
        [field]: value === "" ? undefined : Number(value),
      },
    }));
  }

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm font-semibold text-teal-700">Clinical assessment</p>
        <h1 className="mt-1 text-3xl font-semibold">Patient context</h1>
        <p className="mt-2 text-sm text-slate-600">Use synthetic or de-identified information only.</p>
      </div>
      {error && <div role="alert" className="rounded-xl border border-red-200 bg-red-50 p-4 text-sm text-red-800">{error}</div>}

      <form onSubmit={submit} className="space-y-5">
        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <h2 className="text-lg font-semibold">Required information</h2>
          <div className="mt-4 grid gap-4 md:grid-cols-2">
            <label className="text-sm font-medium text-slate-700">
              Age
              <input required type="number" min={0} max={120} value={payload.age}
                onChange={(event) => setPayload({ ...payload, age: Number(event.target.value) })}
                className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3" />
            </label>
            <label className="text-sm font-medium text-slate-700">
              Sex
              <select required value={payload.sex}
                onChange={(event) => setPayload({ ...payload, sex: event.target.value as "M" | "F" | "X" })}
                className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3">
                <option value="M">M</option><option value="F">F</option><option value="X">X / Not specified</option>
              </select>
            </label>
            <label className="text-sm font-medium text-slate-700 md:col-span-2">
              Chief complaint
              <input required minLength={1} value={payload.chief_complaint}
                onChange={(event) => setPayload({ ...payload, chief_complaint: event.target.value })}
                className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3"
                placeholder="Describe the primary concern" />
            </label>
            <label className="text-sm font-medium text-slate-700 md:col-span-2">
              Symptoms
              <input required value={symptoms} onChange={(event) => setSymptoms(event.target.value)}
                className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3"
                placeholder="fever, cough, dyspnea" />
              <span className="mt-1 block text-xs font-normal text-slate-500">Separate symptoms with commas.</span>
            </label>
          </div>
        </section>

        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <h2 className="text-lg font-semibold">Vital signs</h2>
          <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {[
              ["temperature", "Temperature (C)", "number"],
              ["blood_pressure", "Blood pressure", "text"],
              ["heart_rate", "Heart rate (bpm)", "number"],
              ["respiratory_rate", "Respiratory rate", "number"],
              ["oxygen_saturation", "Oxygen saturation (%)", "number"],
            ].map(([field, label, type]) => (
              <label key={field} className="text-sm font-medium text-slate-700">
                {label}
                <input type={type}
                  value={field === "blood_pressure"
                    ? payload.vital_signs.blood_pressure ?? ""
                    : String(payload.vital_signs[field as keyof PatientContextRequest["vital_signs"]] ?? "")}
                  onChange={(event) => field === "blood_pressure"
                    ? setPayload({ ...payload, vital_signs: { ...payload.vital_signs, blood_pressure: event.target.value } })
                    : setVital(field as keyof PatientContextRequest["vital_signs"], event.target.value)}
                  className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3" />
              </label>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <h2 className="text-lg font-semibold">Laboratory findings</h2>
          <div className="mt-4 grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
            {(["WBC", "Hemoglobin", "Creatinine", "Glucose", "CRP"] as const).map((field) => (
              <label key={field} className="text-sm font-medium text-slate-700">
                {field}
                <input type="number" step="any" value={String(payload.labs[field] ?? "")}
                  onChange={(event) => setLab(field, event.target.value)}
                  className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3" />
              </label>
            ))}
          </div>
        </section>

        <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
          <label className="text-sm font-medium text-slate-700">
            Allergies
            <input value={allergies} onChange={(event) => setAllergies(event.target.value)}
              className="mt-2 w-full rounded-xl border border-slate-300 px-3 py-3"
              placeholder="Penicillin, latex" />
            <span className="mt-1 block text-xs font-normal text-slate-500">Separate allergies with commas.</span>
          </label>
        </section>

        <div className="flex flex-col-reverse gap-3 sm:flex-row sm:justify-end">
          <button type="button" onClick={() => {
            setPayload({ age: 45, sex: "M", chief_complaint: "", symptoms: [], vital_signs: {}, labs: {}, allergies: [] });
            setSymptoms(""); setAllergies(""); setError(null);
          }} className="inline-flex items-center justify-center gap-2 rounded-xl border border-slate-300 px-5 py-3 text-sm font-semibold">
            <RotateCcw className="h-4 w-4" /> Reset
          </button>
          <button type="submit" disabled={submitting} className="inline-flex items-center justify-center gap-2 rounded-xl bg-teal-700 px-5 py-3 text-sm font-semibold text-white disabled:opacity-60">
            <Send className="h-4 w-4" /> {submitting ? "Submitting..." : "Submit assessment"}
          </button>
        </div>
      </form>
    </div>
  );
}
