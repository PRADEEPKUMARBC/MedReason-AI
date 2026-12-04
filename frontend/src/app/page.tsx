import Link from "next/link";
import { Activity, Bot, Database, HeartPulse, Pill, Stethoscope } from "lucide-react";
import { StatusCard } from "@/components/status-card";
import { getAgentHealth, getHealth, getModelInfo } from "@/services/api";

export default async function Home() {
  let health = null;
  let model = null;
  let agent = null;
  try {
    health = await getHealth();
  } catch {}
  try {
    model = await getModelInfo();
  } catch {}
  try {
    agent = await getAgentHealth();
  } catch {}

  const backendAvailable = Boolean(health);
  const modelAvailable = Boolean(model?.model_loaded);
  const agentAvailable = Boolean(agent?.agent_status === "available" || agent?.retrieval_available);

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

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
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
        <StatusCard
          title="AI Agent"
          value={agentAvailable ? "Available" : "Unavailable"}
          detail={agentAvailable ? "Verified retrieval mode is configured." : "The agent health endpoint could not be reached."}
          tone={agentAvailable ? "green" : "red"}
          icon={<Bot className="h-5 w-5" />}
        />
      </div>

      <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-3">
        <Link href="/assistant" className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:border-teal-500">
          <Bot className="h-6 w-6 text-teal-700" />
          <h2 className="mt-4 text-lg font-semibold">AI Healthcare Assistant</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">Ask about general health, symptoms, conditions, tests, and first aid.</p>
        </Link>
        <Link href="/assessment" className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:border-teal-500">
          <Stethoscope className="h-6 w-6 text-teal-700" />
          <h2 className="mt-4 text-lg font-semibold">Start clinical assessment</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">Enter synthetic or de-identified information using verified API fields.</p>
        </Link>
        <Link href="/medicine" className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm hover:border-teal-500">
          <Pill className="h-6 w-6 text-teal-700" />
          <h2 className="mt-4 text-lg font-semibold">Medicine Information</h2>
          <p className="mt-2 text-sm leading-6 text-slate-600">Review cautious educational information and official source links.</p>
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
