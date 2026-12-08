import { OctagonX } from "lucide-react";
import { useEffect, useMemo, useRef, useState } from "react";

const W = 640;
const H = 380;
const PAD = 50;
const MAPS_KEY = import.meta.env.VITE_GOOGLE_MAPS_API_KEY;

let mapsPromise;

function loadGoogleMaps() {
  if (window.google?.maps) return Promise.resolve(window.google.maps);
  if (mapsPromise) return mapsPromise;

  mapsPromise = new Promise((resolve, reject) => {
    const script = document.createElement("script");
    script.src = `https://maps.googleapis.com/maps/api/js?key=${encodeURIComponent(MAPS_KEY)}&v=weekly`;
    script.async = true;
    script.dataset.googleMaps = "true";
    script.onload = () => resolve(window.google.maps);
    script.onerror = () => reject(new Error("Google Maps could not be loaded"));
    document.head.appendChild(script);
  });
  return mapsPromise;
}

function SchematicMap({ nodes, roads, blockedRoads, deliveries }) {
  const lats = nodes.map((node) => node.lat);
  const lngs = nodes.map((node) => node.lng);
  const [minLat, maxLat] = [Math.min(...lats), Math.max(...lats)];
  const [minLng, maxLng] = [Math.min(...lngs), Math.max(...lngs)];
  const project = (node) => ({
    x: PAD + ((node.lng - minLng) / (maxLng - minLng)) * (W - 2 * PAD),
    y: PAD + ((maxLat - node.lat) / (maxLat - minLat)) * (H - 2 * PAD),
  });
  const points = Object.fromEntries(nodes.map((node) => [node.id, { ...project(node), ...node }]));
  const blockedIds = new Set(blockedRoads.map((road) => road.id));

  return (
    <svg
      viewBox={`0 0 ${W} ${H}`}
      role="img"
      aria-label="Schematic map showing simulated villages, warehouses, road closures and delivery routes"
      className="w-full rounded bg-slate-950"
    >
      {roads.map((road) => {
        const from = points[road.from];
        const to = points[road.to];
        return (
          <line
            key={road.id}
            x1={from.x}
            y1={from.y}
            x2={to.x}
            y2={to.y}
            className={blockedIds.has(road.id) ? "stroke-red-500" : "stroke-slate-700"}
            strokeWidth={blockedIds.has(road.id) ? "3" : "1.5"}
            strokeDasharray={blockedIds.has(road.id) ? "8 6" : undefined}
          />
        );
      })}

      {deliveries.map((delivery) => (
        <polyline
          key={delivery.id}
          points={delivery.path.map((id) => `${points[id].x},${points[id].y}`).join(" ")}
          fill="none"
          className={delivery.route_status === "Rerouted" ? "stroke-amber-400" : "stroke-emerald-400"}
          strokeWidth="4"
          strokeLinecap="round"
          strokeLinejoin="round"
        />
      ))}

      {nodes.map((node) => {
        const point = points[node.id];
        return (
          <g key={node.id}>
            {node.kind === "village" ? (
              <circle cx={point.x} cy={point.y} r="10" className="fill-orange-500 stroke-slate-950" strokeWidth="2" />
            ) : (
              <rect x={point.x - 9} y={point.y - 9} width="18" height="18" className="fill-sky-500 stroke-slate-950" strokeWidth="2" />
            )}
            <text x={point.x} y={point.y + 26} textAnchor="middle" className="fill-slate-200 text-[12px]">
              {node.name}
            </text>
          </g>
        );
      })}
    </svg>
  );
}

export default function EmergencyMap({ mapData, deliveries, loading, onBlockRoad }) {
  const mapElement = useRef(null);
  const [mapsStatus, setMapsStatus] = useState(MAPS_KEY ? "loading" : "unconfigured");
  const nodes = useMemo(() => [
    ...mapData.villages.map((village) => ({ ...village, kind: "village" })),
    ...mapData.warehouses.map((warehouse) => ({ ...warehouse, kind: "warehouse" })),
  ], [mapData]);
  const roads = mapData.roads;
  const blockedRoads = mapData.blocked_roads;
  const blockedIds = new Set(blockedRoads.map((road) => road.id));
  const availableRoads = roads.filter((road) => !blockedIds.has(road.id));
  const [selectedRoadId, setSelectedRoadId] = useState("");
  const selectedAvailableRoadId = availableRoads.some((road) => road.id === selectedRoadId)
    ? selectedRoadId
    : availableRoads[0]?.id ?? "";

  useEffect(() => {
    if (!MAPS_KEY) return undefined;
    let active = true;
    loadGoogleMaps()
      .then(() => active && setMapsStatus("ready"))
      .catch(() => active && setMapsStatus("error"));
    return () => { active = false; };
  }, []);

  useEffect(() => {
    if (mapsStatus !== "ready" || !mapElement.current) return undefined;
    const maps = window.google.maps;
    const points = Object.fromEntries(nodes.map((node) => [node.id, { lat: node.lat, lng: node.lng }]));
    const bounds = new maps.LatLngBounds();
    const map = new maps.Map(mapElement.current, {
      center: points[nodes[0].id],
      mapTypeControl: false,
      streetViewControl: false,
      fullscreenControl: true,
      mapTypeId: maps.MapTypeId.ROADMAP,
    });
    const overlays = [];

    nodes.forEach((node) => {
      const position = points[node.id];
      bounds.extend(position);
      overlays.push(new maps.Marker({
        map,
        position,
        title: `${node.name} (simulated ${node.kind})`,
        icon: {
          path: node.kind === "village" ? maps.SymbolPath.CIRCLE : "M -6,-6 6,-6 6,6 -6,6 z",
          fillColor: node.kind === "village" ? "#f97316" : "#0ea5e9",
          fillOpacity: 1,
          strokeColor: "#ffffff",
          strokeWeight: 2,
          scale: node.kind === "village" ? 8 : 1,
        },
      }));
    });

    const blockedSet = new Set(blockedRoads.map((road) => road.id));
    roads.forEach((road) => {
      overlays.push(new maps.Polyline({
        map,
        path: [points[road.from], points[road.to]],
        strokeColor: blockedSet.has(road.id) ? "#ef4444" : "#64748b",
        strokeOpacity: blockedSet.has(road.id) ? 0 : 0.6,
        strokeWeight: blockedSet.has(road.id) ? 4 : 2,
        icons: blockedSet.has(road.id) ? [{
          icon: { path: "M 0,-1 0,1", strokeColor: "#ef4444", strokeOpacity: 1, scale: 4 },
          offset: "0",
          repeat: "12px",
        }] : undefined,
      }));
    });

    deliveries.forEach((delivery) => {
      overlays.push(new maps.Polyline({
        map,
        path: delivery.path.map((id) => points[id]),
        strokeColor: delivery.route_status === "Rerouted" ? "#f59e0b" : "#22c55e",
        strokeOpacity: 0.9,
        strokeWeight: 5,
      }));
    });

    map.fitBounds(bounds, 48);
    return () => overlays.forEach((overlay) => overlay.setMap(null));
  }, [mapsStatus, nodes, roads, blockedRoads, deliveries]);

  return (
    <section aria-labelledby="map-heading" className="rounded-lg border border-slate-800 bg-slate-900 p-4">
      <h2 id="map-heading" className="mb-1 text-lg font-semibold">Emergency Map</h2>
      <p className="mb-3 text-xs text-slate-400" aria-live="polite">
        {mapsStatus === "ready"
          ? "Google base map. All markers, roads and routes are simulated."
          : mapsStatus === "error"
            ? "Google Maps unavailable. Showing simulated schematic."
            : "Simulated locations and routes; no live operational data."}
      </p>

      {mapsStatus === "ready" ? (
        <div ref={mapElement} role="img" aria-label="Google map with simulated village, warehouse, road closure and delivery overlays" className="h-80 w-full rounded bg-slate-950" />
      ) : (
        <SchematicMap nodes={nodes} roads={roads} blockedRoads={blockedRoads} deliveries={deliveries} />
      )}

      <ul className="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-xs text-slate-300">
        <li><span className="text-orange-400" aria-hidden="true">●</span> Affected village</li>
        <li><span className="text-sky-400" aria-hidden="true">■</span> Warehouse</li>
        <li><span className="text-red-400" aria-hidden="true">- -</span> Blocked road</li>
        <li><span className="text-emerald-400" aria-hidden="true">━━</span> Delivery route</li>
      </ul>

      <div className="mt-4 flex flex-wrap items-end gap-3">
        <label className="grid gap-1 text-sm text-slate-300">
          <span>Simulate another road closure</span>
          <select
            value={selectedAvailableRoadId}
            onChange={(event) => setSelectedRoadId(event.target.value)}
            disabled={!availableRoads.length || loading}
            className="min-w-52 rounded border border-slate-700 bg-slate-950 px-3 py-2 text-slate-100 focus-visible:outline focus-visible:outline-2 focus-visible:outline-sky-400"
          >
            {!availableRoads.length && <option value="">All roads blocked</option>}
            {availableRoads.map((road) => <option key={road.id} value={road.id}>{road.id}: {road.from} to {road.to}</option>)}
          </select>
        </label>
        <button
          type="button"
          onClick={() => onBlockRoad(selectedAvailableRoadId)}
          disabled={!selectedAvailableRoadId || loading}
          className="rounded bg-amber-600 px-3 py-2 text-sm font-semibold text-white hover:bg-amber-500 focus-visible:outline focus-visible:outline-2 focus-visible:outline-white disabled:opacity-50"
        >
          {loading ? "Re-evaluating..." : "Block road and rerun"}
        </button>
      </div>

      <h3 className="mb-1 mt-4 text-sm font-semibold text-slate-300">Blocked roads (simulated)</h3>
      <ul className="text-sm">
        {blockedRoads.map((road) => (
          <li key={road.id} className="flex items-center gap-2 text-red-300">
            <OctagonX className="h-4 w-4" aria-hidden="true" />
            {road.name} ({road.reason})
          </li>
        ))}
      </ul>
    </section>
  );
}