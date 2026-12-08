// SIMULATED DATA: not real-time. Replaced by backend API later.

export const emergency = {
  id: "EMG-001",
  type: "Flood",
  status: "Reported",
  overallSeverity: "Critical",
};

// needs: food = packets, water = litres, medical = kits
export const villages = [
  { id: "A", name: "Village A", severity: "Severe", population: 500, lat: 16.52, lng: 80.62, needs: { food: 500, water: 1500, medical: 50 } },
  { id: "B", name: "Village B", severity: "Moderate", population: 300, lat: 16.47, lng: 80.7, needs: { food: 300, water: 900, medical: 30 } },
  { id: "C", name: "Village C", severity: "Critical", population: 700, lat: 16.56, lng: 80.55, needs: { food: 700, water: 2100, medical: 70 } },
];

export const warehouses = [
  { id: "W1", name: "Central Warehouse", lat: 16.5, lng: 80.64, stock: { food: 900, water: 2500, medical: 80 } },
  { id: "W2", name: "District Depot", lat: 16.43, lng: 80.58, stock: { food: 400, water: 1800, medical: 40 } },
];

export const vehicles = [
  { id: "V1", type: "Truck", capacity: 600, status: "Available", location: "W1", destination: null },
  { id: "V2", type: "Truck", capacity: 600, status: "Available", location: "W1", destination: null },
  { id: "V3", type: "Light Van", capacity: 250, status: "Available", location: "W2", destination: null },
  { id: "V4", type: "Boat", capacity: 150, status: "Available", location: "W2", destination: null },
];

export const blockedRoads = [
  { id: "R1", name: "Highway link W1 to Village C", reason: "Flooded", from: "W1", to: "C" },
];

export const roads = [
  { id: "R1", from: "W1", to: "C" },
  { id: "R2", from: "W1", to: "A" },
  { id: "R3", from: "W1", to: "B" },
  { id: "R4", from: "W2", to: "A" },
  { id: "R5", from: "W2", to: "B" },
  { id: "R6", from: "W2", to: "C" },
  { id: "R7", from: "A", to: "C" },
  { id: "R8", from: "A", to: "B" },
];

export const deliveries = []; // filled by Logistics Agent later

// Agent states: Idle | Running | Done | Failed. Backend will drive these later.
export const agents = [
  { id: "weather", name: "Weather Agent", state: "Idle", task: "Waiting for emergency report" },
  { id: "inventory", name: "Inventory Agent", state: "Idle", task: "Waiting for risk assessment" },
  { id: "route", name: "Route Agent", state: "Idle", task: "Waiting for inventory check" },
  { id: "logistics", name: "Logistics Agent", state: "Idle", task: "Waiting for route evaluation" },
  { id: "coordinator", name: "Coordinator", state: "Idle", task: "Waiting for agent outputs" },
];