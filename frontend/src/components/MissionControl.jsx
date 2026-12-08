import { Play, Loader } from "lucide-react";

export default function MissionControl({ onRun, loading, error }) {
  return (
    <section aria-labelledby="mission-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="mission-heading" className="mb-3 text-lg font-semibold">Mission Control</h2>
      <p className="mb-3 text-sm text-slate-400">
        Runs the agent workflow on the simulated flood scenario. Dispatch still needs human approval.
      </p>
      <button
        type="button"
        onClick={onRun}
        disabled={loading}
        aria-busy={loading}
        className="inline-flex items-center gap-2 rounded bg-red-600 px-4 py-2 text-sm font-semibold text-white hover:bg-red-500 focus:outline-none focus-visible:ring-2 focus-visible:ring-white disabled:opacity-60"
      >
        {loading ? <Loader className="h-4 w-4 animate-spin" aria-hidden="true" /> : <Play className="h-4 w-4" aria-hidden="true" />}
        {loading ? "Running agents..." : "Run Flood Simulation"}
      </button>
      {error && (
        <p role="alert" className="mt-3 text-sm text-red-300">
          {error}
        </p>
      )}
    </section>
  );
}