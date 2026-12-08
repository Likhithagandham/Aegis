import { OctagonX } from "lucide-react";
import { villages, warehouses, blockedRoads } from "../data/mockData";

const W = 640;
const H = 380;
const PAD = 50;

const nodes = [
  ...villages.map((v) => ({ ...v, kind: "village" })),
  ...warehouses.map((w) => ({ ...w, kind: "warehouse" })),
];

const lats = nodes.map((n) => n.lat);
const lngs = nodes.map((n) => n.lng);
const [minLat, maxLat] = [Math.min(...lats), Math.max(...lats)];
const [minLng, maxLng] = [Math.min(...lngs), Math.max(...lngs)];

function project(n) {
  return {
    x: PAD + ((n.lng - minLng) / (maxLng - minLng)) * (W - 2 * PAD),
    y: PAD + ((maxLat - n.lat) / (maxLat - minLat)) * (H - 2 * PAD),
  };
}

const points = Object.fromEntries(nodes.map((n) => [n.id, { ...project(n), ...n }]));

export default function EmergencyMap() {
  return (
    <section aria-labelledby="map-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="map-heading" className="mb-1 text-lg font-semibold">Emergency Map</h2>
      <p className="mb-3 text-xs text-slate-400">
        Schematic view from simulated coordinates. Google Maps replaces this later.
      </p>

      <svg
        viewBox={`0 0 ${W} ${H}`}
        role="img"
        aria-label="Schematic map showing 3 affected villages, 2 warehouses and 1 blocked road"
        className="w-full rounded bg-slate-950"
      >
        {blockedRoads.map((r) => {
          const a = points[r.from];
          const b = points[r.to];
          return (
            <g key={r.id}>
              <line x1={a.x} y1={a.y} x2={b.x} y2={b.y} className="stroke-red-500" strokeWidth="3" strokeDasharray="8 6" />
              <text x={(a.x + b.x) / 2} y={(a.y + b.y) / 2 - 8} textAnchor="middle" className="fill-red-300 text-[12px] font-semibold">
                ✕ Blocked
              </text>
            </g>
          );
        })}

        {nodes.map((n) => {
          const p = points[n.id];
          return (
            <g key={n.id}>
              {n.kind === "village" ? (
                <circle cx={p.x} cy={p.y} r="10" className="fill-orange-500 stroke-slate-950" strokeWidth="2" />
              ) : (
                <rect x={p.x - 9} y={p.y - 9} width="18" height="18" className="fill-sky-500 stroke-slate-950" strokeWidth="2" />
              )}
              <text x={p.x} y={p.y + 26} textAnchor="middle" className="fill-slate-200 text-[12px]">
                {n.name}
              </text>
            </g>
          );
        })}
      </svg>

      <ul className="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-xs text-slate-300">
        <li>● Affected village</li>
        <li>■ Warehouse</li>
        <li>- - Blocked road</li>
      </ul>

      <h3 className="mb-1 mt-4 text-sm font-semibold text-slate-300">Blocked roads</h3>
      <ul className="text-sm">
        {blockedRoads.map((r) => (
          <li key={r.id} className="flex items-center gap-2 text-red-300">
            <OctagonX className="h-4 w-4" aria-hidden="true" />
            {r.name} ({r.reason})
          </li>
        ))}
      </ul>
    </section>
  );
}