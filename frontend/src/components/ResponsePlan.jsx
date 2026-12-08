import { TriangleAlert, ShieldCheck, CircleCheck } from "lucide-react";

export default function ResponsePlan({ plan, approved, onApprove }) {
  return (
    <section aria-labelledby="plan-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="plan-heading" className="mb-3 text-lg font-semibold">Response Plan</h2>

      {!plan ? (
        <p className="text-sm text-slate-400">No plan yet. Run the simulation to generate one.</p>
      ) : (
        <>
          <p className="mb-3 text-sm text-slate-400">
            Overall risk: <span className="font-semibold text-slate-100">{plan.overall_risk}</span>
            {" · "}Data: {plan.data_source}
          </p>

          <h3 className="mb-2 text-sm font-semibold text-slate-300">Warnings for the emergency manager</h3>
          {plan.warnings.length === 0 ? (
            <p className="mb-4 text-sm text-slate-400">No warnings.</p>
          ) : (
            <ul className="mb-4 space-y-2">
              {plan.warnings.map((w) => (
                <li key={w} className="flex items-start gap-2 text-sm text-orange-300">
                  <TriangleAlert className="mt-0.5 h-4 w-4 shrink-0" aria-hidden="true" />
                  {w}
                </li>
              ))}
            </ul>
          )}

          {approved ? (
            <p role="status" className="flex items-center gap-2 text-sm font-semibold text-green-300">
              <CircleCheck className="h-4 w-4" aria-hidden="true" />
              Dispatch approved (simulated). No real vehicles were sent.
            </p>
          ) : (
            <button
              type="button"
              onClick={onApprove}
              className="inline-flex items-center gap-2 rounded bg-green-700 px-4 py-2 text-sm font-semibold text-white hover:bg-green-600 focus:outline-none focus-visible:ring-2 focus-visible:ring-white"
            >
              <ShieldCheck className="h-4 w-4" aria-hidden="true" />
              Approve dispatch
            </button>
          )}
        </>
      )}
    </section>
  );
}