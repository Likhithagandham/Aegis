import { useState } from "react";
import Header from "./components/Header";
import OverviewCards from "./components/OverviewCards";
import MissionControl from "./components/MissionControl";
import ResponsePlan from "./components/ResponsePlan";
import EmergencyMap from "./components/EmergencyMap";
import SupplyInventory from "./components/SupplyInventory";
import AgentActivity from "./components/AgentActivity";
import DeliveryTable from "./components/DeliveryTable";
import VehicleFleet from "./components/VehicleFleet";
import { agents as initialAgents, deliveries as initialDeliveries } from "./data/mockData";
import { runSimulation } from "./services/api";

export default function App() {
  const [agents, setAgents] = useState(initialAgents);
  const [deliveries, setDeliveries] = useState(initialDeliveries);
  const [plan, setPlan] = useState(null);
  const [approved, setApproved] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  async function handleRun() {
    setLoading(true);
    setError(null);
    try {
      const result = await runSimulation();
      setAgents(result.agents);
      setDeliveries(result.deliveries);
      setPlan(result.plan);
      setApproved(false);
    } catch {
      setError("Backend not reachable. Start the FastAPI server and try again.");
    } finally {
      setLoading(false);
    }
  }

  function handleApprove() {
    setApproved(true);
    setDeliveries((list) => list.map((d) => ({ ...d, status: "Approved" })));
  }

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <Header />
      <main className="mx-auto max-w-7xl space-y-8 p-6">
        <OverviewCards deliveries={deliveries} />
        <MissionControl onRun={handleRun} loading={loading} error={error} />
        <ResponsePlan plan={plan} approved={approved} onApprove={handleApprove} />
        <EmergencyMap />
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