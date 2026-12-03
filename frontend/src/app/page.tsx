import Link from "next/link";
import { Activity, Database, HeartPulse, Stethoscope } from "lucide-react";
import { StatusCard } from "@/components/status-card";
import { getHealth, getModelInfo } from "@/services/api";

export default async function Home() {
  let health = null;
  let model = null;
  try {
    health = await getHealth();
  } catch {}
  try {
    model = await getModelInfo();
  } catch {}

  const backendAvailable = Boolean(health);
  const modelAvailable = Boolean(model?.model_loaded);

  return (
    <div className="space-y-6">
      <section className="overflow-hidden rounded-3xl bg-[#0f2747] px-6 py-8 text-white sm:px-8">
        <p className="text-sm font-semibold text-teal-300">Clinical research workspace</p>
        <h1 className="mt-2 text-3xl font-semibold sm:text-4xl">Medical-CDSS Dashboard</h1>
        <p className="mt-4 max-w-2xl leading-7 text-slate-200">
          Explore medical question answering and clinical assessment workflows. This is an
          experimental research prototype and is not a clinically validated diagnostic device.
        </p>
      </section>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <StatusCard
          title="Backend"
          value={backendAvailable ? "Available" : "Unavailable"}
          detail={backendAvailable ? "FastAPI is responding." : "FastAPI could not be reached."}
          tone={backendAvailable ? "green" : "red"}
          icon={<Activity className="h-5 w-5" />}
        />
        <StatusCard
          title="Model"
          value={modelAvailable ? "Available" : "Unavailable"}
          detail={modelAvailable ? "A model checkpoint is loaded." : "The GPT-2 fine-tuned checkpoint is not available."}
          tone={modelAvailable ? "green" : "amber"}
          icon={<HeartPulse className="h-5 w-5" />}
        />
        <StatusCard
          title="Dataset"
          value="MedQA"
          detail="10,178 train, 1,272 validation, and 1,273 test examples."
          tone="slate"
          icon={<Database className="h-5 w-5" />}
        />
        <StatusCard
          title="Health Status"
          value={health?.status ?? "Unknown"}
          detail={health ? `API version ${health.version}` : "No verified health response is available."}
          tone={health?.status === "healthy" ? "green" : "amber"}
          icon={<Stethoscope className="h-5 w-5" />}
        />
      </div>

      <div className="grid gap-4 lg:grid-cols-2">
        <Link href="/assessment" className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:border-teal-500">
          <h2 className="text-lg font-semibold">Start clinical assessment</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">Enter synthetic or de-identified information using verified API fields.</p>
        </Link>
        <Link href="/about" className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:border-teal-500">
          <h2 className="text-lg font-semibold">Research safety notice</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">This system is not a substitute for qualified medical judgment.</p>
        </Link>
      </div>

      <section className="rounded-2xl border border-amber-200 bg-amber-50 p-5 text-sm leading-6 text-amber-950">
        <strong>Medical disclaimer:</strong> This is an experimental research and educational prototype.
        It is not a clinically validated medical device and must not be used as a substitute for
        professional medical judgment.
      </section>
    </div>
  );
}
