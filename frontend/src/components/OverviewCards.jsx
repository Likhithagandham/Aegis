import { Activity, MapPin, Users, Truck } from "lucide-react";
import SeverityBadge from "./SeverityBadge";
import { emergency, villages } from "../data/mockData";

function Card({ icon: Icon, label, children }) {
  return (
    <div className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <div className="mb-2 flex items-center gap-2 text-sm text-slate-400">
        <Icon className="h-4 w-4" aria-hidden="true" />
        {label}
      </div>
      <div className="text-2xl font-bold">{children}</div>
    </div>
  );
}

export default function OverviewCards({ deliveries = [] }) {
  const population = villages.reduce((sum, v) => sum + v.population, 0);
  const pending = deliveries.filter((d) => d.status === "Pending").length;

  return (
    <section aria-labelledby="overview-heading">
      <h2 id="overview-heading" className="mb-3 text-lg font-semibold">
        Emergency Overview
      </h2>
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
        <Card icon={Activity} label={`Active: ${emergency.type}`}>
          <SeverityBadge level={emergency.overallSeverity} />
        </Card>
        <Card icon={MapPin} label="Affected villages">{villages.length}</Card>
        <Card icon={Users} label="Estimated population affected">
          {population.toLocaleString()}
        </Card>
        <Card icon={Truck} label="Pending delivery missions">{pending}</Card>
      </div>
    </section>
  );
}