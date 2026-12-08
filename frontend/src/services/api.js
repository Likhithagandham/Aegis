const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";
const API_KEY = import.meta.env.VITE_API_KEY ?? "";

export async function runSimulation() {
  const res = await fetch(`${API_URL}/api/simulate`, {
    method: "POST",
    headers: { "X-API-Key": API_KEY },
  });
  if (!res.ok) throw new Error(`Backend returned ${res.status}`);
  return res.json();
}