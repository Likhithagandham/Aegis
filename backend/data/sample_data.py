"""SIMULATED scenario data. Not real-time. Replace with Firestore later."""

EMERGENCY = {
    "id": "EMG-001",
    "type": "Flood",
    "status": "Reported",
    "overall_severity": "Critical",
}

# needs: food = packets, water = litres, medical = kits
VILLAGES = [
    {"id": "A", "name": "Village A", "severity": "Severe", "population": 500,
     "lat": 16.52, "lng": 80.62, "needs": {"food": 500, "water": 1500, "medical": 50}},
    {"id": "B", "name": "Village B", "severity": "Moderate", "population": 300,
     "lat": 16.47, "lng": 80.70, "needs": {"food": 300, "water": 900, "medical": 30}},
    {"id": "C", "name": "Village C", "severity": "Critical", "population": 700,
     "lat": 16.56, "lng": 80.55, "needs": {"food": 700, "water": 2100, "medical": 70}},
]

WAREHOUSES = [
    {"id": "W1", "name": "Central Warehouse", "lat": 16.50, "lng": 80.64,
     "stock": {"food": 900, "water": 2500, "medical": 80}},
    {"id": "W2", "name": "District Depot", "lat": 16.43, "lng": 80.58,
     "stock": {"food": 400, "water": 1800, "medical": 40}},
]

VEHICLES = [
    {"id": "V1", "type": "Truck", "capacity": 600, "status": "Available", "location": "W1", "destination": None},
    {"id": "V2", "type": "Truck", "capacity": 600, "status": "Available", "location": "W1", "destination": None},
    {"id": "V3", "type": "Light Van", "capacity": 250, "status": "Available", "location": "W2", "destination": None},
    {"id": "V4", "type": "Boat", "capacity": 150, "status": "Available", "location": "W2", "destination": None},
]

BLOCKED_ROADS = [
    {"id": "R1", "name": "Highway link W1 to Village C", "reason": "Flooded", "from": "W1", "to": "C"},
]

# Road network (simulated). Distances are computed from coordinates.
ROADS = [
    {"id": "R1", "from": "W1", "to": "C"},  # blocked in BLOCKED_ROADS above
    {"id": "R2", "from": "W1", "to": "A"},
    {"id": "R3", "from": "W1", "to": "B"},
    {"id": "R4", "from": "W2", "to": "A"},
    {"id": "R5", "from": "W2", "to": "B"},
    {"id": "R6", "from": "W2", "to": "C"},
    {"id": "R7", "from": "A", "to": "C"},
    {"id": "R8", "from": "A", "to": "B"},
]

# Simulated weather feed (not real-time)
WEATHER = {
    "source": "Simulated",
    "forecast": "Heavy rain expected to continue for 12 hours",
    "worsening": True,
    "rainfall_mm_24h": {"A": 140, "B": 80, "C": 190},
}

from copy import deepcopy


def build_scenario() -> dict:
    """Fresh copy of the full scenario so callers can't mutate the originals."""
    return deepcopy({
        "emergency": EMERGENCY,
        "villages": VILLAGES,
        "warehouses": WAREHOUSES,
        "vehicles": VEHICLES,
        "roads": ROADS,
        "blocked_roads": BLOCKED_ROADS,
        "weather": WEATHER,
    })