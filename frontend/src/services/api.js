const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";
const API_KEY = import.meta.env.VITE_API_KEY ?? "";

export async function runSimulation(additionalBlockedRoadIds = []) {
  const res = await fetch(`${API_URL}/api/simulate`, {
    method: "POST",
    headers: { "Content-Type": "application/json", "X-API-Key": API_KEY },
    body: JSON.stringify({ additional_blocked_road_ids: additionalBlockedRoadIds }),
  });
  if (!res.ok) {
    const error = new Error(`Backend returned ${res.status}`);
    error.status = res.status;
    throw error;
  }
  return res.json();
}