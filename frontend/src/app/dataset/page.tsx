import { StatusCard } from "@/components/status-card";
import { Database } from "lucide-react";

export default function DatasetPage() {
  return (
    <div className="space-y-6">
      <div><p className="text-sm font-semibold text-teal-700">Data inventory</p><h1 className="mt-1 text-3xl font-semibold">MedQA dataset</h1></div>
      <div className="grid gap-4 md:grid-cols-3">
        <StatusCard title="Training" value="10,178" detail="Verified MedQA training examples." tone="slate" icon={<Database className="h-5 w-5" />} />
        <StatusCard title="Validation" value="1,272" detail="Verified MedQA validation examples." tone="slate" icon={<Database className="h-5 w-5" />} />
        <StatusCard title="Testing" value="1,273" detail="Verified MedQA test examples." tone="slate" icon={<Database className="h-5 w-5" />} />
      </div>
      <section className="rounded-2xl border border-slate-200 bg-white p-6 text-sm leading-7 text-slate-700">
        <p>MedQA is a medical multiple-choice question dataset. It is not a collection of real patient medical records.</p>
        <p className="mt-3">No other dataset statistics are displayed because they have not been independently verified by this frontend audit.</p>
      </section>
    </div>
  );
}
