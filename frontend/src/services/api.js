const API_URL = import.meta.env.VITE_API_URL ?? "http://localhost:8000";

// Expected response: { agents: [...], deliveries: [...] }
export async function runSimulation() {
  const res = await fetch(`${API_URL}/api/simulate`, { method: "POST" });
  if (!res.ok) throw new Error(`Backend returned ${res.status}`);
  return res.json();
}