import { getHealth } from "@/services/api";
import { StatusCard } from "@/components/status-card";
import { Activity } from "lucide-react";

export default async function HealthPage() {
  let health = null;
  let unavailable = false;
  try {
    health = await getHealth();
  } catch {
    unavailable = true;
  }

  return (
    <div className="space-y-6">
      <div><p className="text-sm font-semibold text-teal-700">Operations</p><h1 className="mt-1 text-3xl font-semibold">System health</h1></div>
      {unavailable ? (
        <div className="rounded-2xl border border-red-200 bg-red-50 p-5 text-sm text-red-800">FastAPI is unavailable at the configured backend URL.</div>
      ) : (
        <div className="grid gap-4 md:grid-cols-3">
          <StatusCard title="Backend" value="Connected" detail="The FastAPI health endpoint responded." tone="green" icon={<Activity className="h-5 w-5" />} />
          <StatusCard title="API Status" value={health?.status ?? "Unknown"} detail={health?.model_loaded ? "A model is loaded." : "The model is not loaded."} tone={health?.model_loaded ? "green" : "amber"} />
          <StatusCard title="API Version" value={health?.version ?? "Unknown"} detail="Verified health response field." tone="slate" />
        </div>
      )}
      <section className="rounded-2xl border border-slate-200 bg-white p-5 text-sm leading-6 text-slate-600">
        Developer diagnostics do not expose secrets or stack traces through this page.
      </section>
    </div>
  );
}
