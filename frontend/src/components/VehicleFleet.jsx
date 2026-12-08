import { Truck } from "lucide-react";
import { vehicles, warehouses } from "../data/mockData";

const STATUSES = ["Available", "Dispatched", "Returning"];

export default function VehicleFleet() {
  const locationName = (id) => warehouses.find((w) => w.id === id)?.name ?? id;

  return (
    <section aria-labelledby="fleet-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="fleet-heading" className="mb-3 text-lg font-semibold">Vehicle Fleet</h2>

      <p className="mb-3 text-sm text-slate-400">
        Total: <span className="font-semibold text-slate-100">{vehicles.length}</span>
        {STATUSES.map((s) => (
          <span key={s}>
            {" · "}{s}:{" "}
            <span className="font-semibold text-slate-100">
              {vehicles.filter((v) => v.status === s).length}
            </span>
          </span>
        ))}
      </p>

      <ul className="grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
        {vehicles.map((v) => (
          <li key={v.id} className="rounded border border-slate-800 p-3 text-sm">
            <p className="flex items-center gap-2 font-medium">
              <Truck className="h-4 w-4" aria-hidden="true" />
              {v.id} · {v.type}
            </p>
            <p className="text-slate-400">Capacity: {v.capacity} units</p>
            <p className="text-slate-400">Status: {v.status}</p>
            <p className="text-slate-400">At: {locationName(v.location)}</p>
            <p className="text-slate-400">Destination: {v.destination ?? "None"}</p>
          </li>
        ))}
      </ul>
    </section>
  );
}