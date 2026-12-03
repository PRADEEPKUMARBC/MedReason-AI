import type { ReactNode } from "react";

export function StatusCard({
  title,
  value,
  detail,
  tone = "slate",
  icon,
}: {
  title: string;
  value: string;
  detail: string;
  tone?: "slate" | "green" | "amber" | "red";
  icon?: ReactNode;
}) {
  const tones = {
    slate: "bg-slate-100 text-slate-700",
    green: "bg-emerald-100 text-emerald-800",
    amber: "bg-amber-100 text-amber-800",
    red: "bg-red-100 text-red-800",
  };

  return (
    <section className="rounded-2xl border border-slate-200 bg-white p-5 shadow-sm">
      <div className="flex items-start justify-between gap-4">
        <div>
          <p className="text-sm font-medium text-slate-500">{title}</p>
          <p className="mt-2 text-xl font-semibold text-slate-950">{value}</p>
        </div>
        {icon && (
          <span className={`grid h-10 w-10 place-items-center rounded-xl ${tones[tone]}`}>
            {icon}
          </span>
        )}
      </div>
      <p className="mt-3 text-sm leading-6 text-slate-600">{detail}</p>
    </section>
  );
}
