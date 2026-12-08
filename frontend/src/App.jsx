import { useState } from "react";
import Header from "./components/Header";
import OverviewCards from "./components/OverviewCards";
import SupplyInventory from "./components/SupplyInventory";
import VehicleFleet from "./components/VehicleFleet";
import AgentActivity from "./components/AgentActivity";
import MissionControl from "./components/MissionControl";
import DeliveryTable from "./components/DeliveryTable";
import EmergencyMap from "./components/EmergencyMap";
import { agents as initialAgents, deliveries as initialDeliveries } from "./data/mockData";
import { runSimulation } from "./services/api";


export default function App() {
  const [agents, setAgents] = useState(initialAgents);
  const [deliveries, setDeliveries] = useState(initialDeliveries);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleRun() {
    setLoading(true);
    setError(null);
    try {
      const result = await runSimulation();
      setAgents(result.agents);
      setDeliveries(result.deliveries);
    } catch {
      setError("Backend not reachable. Start the FastAPI server and try again.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <Header />
      <main className="mx-auto max-w-7xl space-y-8 p-6">
        <OverviewCards deliveries={deliveries} />
        <MissionControl onRun={handleRun} loading={loading} error={error} />
        <EmergencyMap /> <div className="grid gap-6 lg:grid-cols-3"></div>

        <div className="grid gap-6 lg:grid-cols-3">
          <div className="lg:col-span-2">
            <SupplyInventory />
          </div>
          <AgentActivity agents={agents} />
        </div>
        <DeliveryTable deliveries={deliveries} />
        <VehicleFleet />
      </main>
    </div>
  );
} 