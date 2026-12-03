import { getModelInfo } from "@/services/api";
import { StatusCard } from "@/components/status-card";
import { Box, Cpu, Database } from "lucide-react";

export default async function ModelInfoPage() {
  let model = null;
  try {
    model = await getModelInfo();
  } catch {}

  return (
    <div className="space-y-6">
      <div>
        <p className="text-sm font-semibold text-teal-700">Model registry</p>
        <h1 className="mt-1 text-3xl font-semibold">Model information</h1>
      </div>
      {model ? (
        <div className="grid gap-4 md:grid-cols-3">
          <StatusCard title="Model" value={model.model_name} detail={`Status: ${model.status}`} tone="slate" icon={<Box className="h-5 w-5" />} />
          <StatusCard title="Architecture" value={model.base_model.toUpperCase()} detail={`Version ${model.version}`} tone="slate" icon={<Cpu className="h-5 w-5" />} />
          <StatusCard title="Checkpoint" value={model.model_loaded ? "Loaded" : "Unavailable"} detail={model.model_loaded ? "Loaded model available." : "models/final/config.json is missing."} tone={model.model_loaded ? "green" : "amber"} icon={<Database className="h-5 w-5" />} />
        </div>
      ) : (
        <div className="rounded-2xl border border-red-200 bg-red-50 p-5 text-sm text-red-800">Backend model information could not be retrieved.</div>
      )}
      <section className="rounded-2xl border border-slate-200 bg-white p-6">
        <dl className="grid gap-5 sm:grid-cols-2">
          <div><dt className="text-sm text-slate-500">Training data</dt><dd className="mt-1 font-medium">{model?.training_data ?? "Unavailable"}</dd></div>
          <div><dt className="text-sm text-slate-500">Accuracy</dt><dd className="mt-1 font-medium">{model?.accuracy ?? "NOT EVALUATED"}</dd></div>
          <div><dt className="text-sm text-slate-500">Fine-tuning</dt><dd className="mt-1 font-medium">Not completed</dd></div>
          <div><dt className="text-sm text-slate-500">Runtime</dt><dd className="mt-1 font-medium">CPU-only; constrained by available memory</dd></div>
        </dl>
      </section>
    </div>
  );
}
