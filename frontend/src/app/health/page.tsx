"use client";

import { useCallback, useEffect, useState } from "react";
import { StatusCard } from "@/components/status-card";
import { Activity, RefreshCw } from "lucide-react";
import type { AgentHealthResponse, HealthResponse } from "@/types/api";

export default function HealthPage() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [agent, setAgent] = useState<AgentHealthResponse | null>(null);
  const [unavailable, setUnavailable] = useState(false);
  const [checking, setChecking] = useState(false);

  const refresh = useCallback(async () => {
    setChecking(true);
    setUnavailable(false);
    try {
      const [healthResponse, agentResponse] = await Promise.all([
        fetch("/api/health", { cache: "no-store" }),
        fetch("/api/healthcare-agent/health", { cache: "no-store" }),
      ]);
      if (!healthResponse.ok) throw new Error("Backend unavailable");
      setHealth(await healthResponse.json());
      setAgent(agentResponse.ok ? await agentResponse.json() : null);
      if (!agentResponse.ok) setUnavailable(false);
    } catch {
      setHealth(null);
      setAgent(null);
      setUnavailable(true);
    } finally {
      setChecking(false);
    }
  }, []);

  useEffect(() => {
    const timer = window.setTimeout(() => { void refresh(); }, 0);
    return () => window.clearTimeout(timer);
  }, [refresh]);

  return (
    <div className="space-y-6">
      <div className="flex items-start justify-between gap-4">
        <div><p className="text-sm font-semibold text-teal-700">Operations</p><h1 className="mt-1 text-3xl font-semibold">System health</h1></div>
        <button type="button" onClick={refresh} disabled={checking} className="inline-flex items-center gap-2 rounded-xl border border-slate-300 bg-white px-4 py-2 text-sm font-semibold disabled:opacity-50">
          <RefreshCw className={`h-4 w-4 ${checking ? "animate-spin" : ""}`} /> Refresh
        </button>
      </div>
      {unavailable ? (
        <div className="rounded-2xl border border-red-200 bg-red-50 p-5 text-sm text-red-800">FastAPI is unavailable at the configured backend URL.</div>
      ) : (
        <div className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
          <StatusCard title="Backend" value="Connected" detail="The FastAPI health endpoint responded." tone="green" icon={<Activity className="h-5 w-5" />} />
          <StatusCard title="API Status" value={health?.status ?? "Unknown"} detail={health?.model_loaded ? "A model is loaded." : "The model is not loaded."} tone={health?.model_loaded ? "green" : "amber"} />
          <StatusCard title="API Version" value={health?.version ?? "Unknown"} detail="Verified health response field." tone="slate" />
          <StatusCard title="AI Agent" value={agent?.agent_status ?? "Unavailable"} detail={agent ? `Answer mode: ${agent.answer_mode}` : "Agent health was not returned."} tone={agent?.retrieval_available ? "green" : "red"} />
        </div>
      )}
      <section className="rounded-2xl border border-slate-200 bg-white p-5 text-sm leading-6 text-slate-600">
        Developer diagnostics do not expose secrets or stack traces through this page.
      </section>
    </div>
  );
}
