import { Siren } from "lucide-react";

export default function Header() {
  return (
    <header className="flex items-center justify-between border-b border-slate-800 bg-slate-900 px-6 py-4">
      <div className="flex items-center gap-3">
        <Siren className="h-7 w-7 text-red-500" aria-hidden="true" />
        <div>
          <h1 className="text-xl font-bold leading-tight">AEGIS</h1>
          <p className="text-xs text-slate-400">One Network. Every Response. Every Life.</p>
        </div>
      </div>
      <span className="rounded border border-slate-600 px-2 py-1 text-xs text-slate-300">
        Simulated data
      </span>
    </header>
  );
}