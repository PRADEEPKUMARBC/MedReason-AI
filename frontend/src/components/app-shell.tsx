"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import {
  Activity,
  CircleHelp,
  Database,
  Gauge,
  HeartPulse,
  Menu,
  MessageCircle,
  Pill,
  Stethoscope,
  X,
} from "lucide-react";
import { useState, type ReactNode } from "react";

const navigation = [
  { href: "/", label: "Dashboard", icon: Gauge },
  { href: "/assistant", label: "AI Healthcare Assistant", icon: MessageCircle },
  { href: "/medicine", label: "Medicine Information", icon: Pill },
  { href: "/assessment", label: "Clinical Assessment", icon: Stethoscope },
  { href: "/model-info", label: "Model Information", icon: HeartPulse },
  { href: "/health", label: "System Health", icon: Activity },
  { href: "/dataset", label: "Dataset", icon: Database },
  { href: "/about", label: "About & Safety", icon: CircleHelp },
];

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);

  return (
    <div className="min-h-screen lg:grid lg:grid-cols-[260px_minmax(0,1fr)]">
      <aside
        className={`fixed inset-y-0 left-0 z-40 w-[260px] bg-[#0f2747] px-4 py-5 text-white transition-transform lg:static lg:translate-x-0 ${
          open ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        <div className="mb-8 flex items-center justify-between px-2">
          <Link href="/" className="flex items-center gap-3" onClick={() => setOpen(false)}>
            <span className="grid h-10 w-10 place-items-center rounded-xl bg-teal-500">
              <HeartPulse className="h-5 w-5" />
            </span>
            <div>
              <p className="font-semibold">Medical-CDSS</p>
              <p className="text-xs text-slate-300">Research prototype</p>
            </div>
          </Link>
          <button
            type="button"
            className="rounded-lg p-2 lg:hidden"
            aria-label="Close navigation"
            onClick={() => setOpen(false)}
          >
            <X className="h-5 w-5" />
          </button>
        </div>

        <nav className="space-y-1" aria-label="Primary navigation">
          {navigation.map((item) => {
            const Icon = item.icon;
            const active = pathname === item.href;
            return (
              <Link
                key={item.href}
                href={item.href}
                onClick={() => setOpen(false)}
                className={`flex items-center gap-3 rounded-xl px-3 py-3 text-sm transition ${
                  active
                    ? "bg-white text-[#0f2747] shadow-sm"
                    : "text-slate-200 hover:bg-white/10"
                }`}
              >
                <Icon className="h-4 w-4" />
                {item.label}
              </Link>
            );
          })}
        </nav>
      </aside>

      {open && (
        <button
          type="button"
          aria-label="Close navigation overlay"
          className="fixed inset-0 z-30 bg-slate-950/40 lg:hidden"
          onClick={() => setOpen(false)}
        />
      )}

      <div className="min-w-0">
        <header className="sticky top-0 z-20 flex h-16 items-center justify-between border-b border-slate-200 bg-white/95 px-4 backdrop-blur sm:px-6 lg:px-8">
          <button
            type="button"
            className="rounded-lg border border-slate-200 p-2 lg:hidden"
            aria-label="Open navigation"
            onClick={() => setOpen(true)}
          >
            <Menu className="h-5 w-5" />
          </button>
          <div className="ml-auto flex items-center gap-2 text-xs text-slate-500">
            <span className="h-2 w-2 rounded-full bg-amber-500" />
            Research environment
          </div>
        </header>
        <main className="mx-auto max-w-7xl p-4 sm:p-6 lg:p-8">{children}</main>
      </div>
    </div>
  );
}
