import { Circle, Loader, CircleCheck, CircleX } from "lucide-react";

const STATE_UI = {
  Idle: { icon: Circle, cls: "text-slate-400" },
  Running: { icon: Loader, cls: "text-blue-300 animate-spin" },
  Done: { icon: CircleCheck, cls: "text-green-300" },
  Failed: { icon: CircleX, cls: "text-red-300" },
};

export default function AgentActivity({ agents }) {
  return (
    <section aria-labelledby="agents-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="agents-heading" className="mb-3 text-lg font-semibold">AI Agent Activity</h2>
      <ul className="space-y-3" aria-live="polite">
        {agents.map((a) => {
          const { icon: Icon, cls } = STATE_UI[a.state] ?? STATE_UI.Idle;
          return (
            <li key={a.id} className="flex items-start gap-3 text-sm">
              <Icon className={`mt-0.5 h-4 w-4 shrink-0 ${cls}`} aria-hidden="true" />
              <div>
                <p className="font-medium">
                  {a.name} <span className="text-slate-400">({a.state})</span>
                </p>
                <p className="text-slate-400">{a.task}</p>
              </div>
            </li>
          );
        })}
      </ul>
    </section>
  );
}