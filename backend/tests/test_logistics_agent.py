from agents.inventory_agent import run_inventory_agent
from agents.logistics_agent import load_units, run_logistics_agent
from agents.route_agent import run_route_agent
from data import sample_data as d


def _plan(blocked=None, vehicles=None):
    blocked = d.BLOCKED_ROADS if blocked is None else blocked
    vehicles = d.VEHICLES if vehicles is None else vehicles
    inv = run_inventory_agent(d.VILLAGES, d.WAREHOUSES)
    routes = run_route_agent(d.VILLAGES, d.WAREHOUSES, d.ROADS, blocked)
    return run_logistics_agent(inv, routes, vehicles, d.WAREHOUSES)


def test_critical_village_is_served_first_and_fully():
    plan = _plan()
    assert plan["deliveries"][0]["destination"] == "Village C"
    assert "C" not in [u["village_id"] for u in plan["unserved"]]


def test_delivery_uses_rerouted_path_around_blockage():
    first = _plan()["deliveries"][0]
    assert first["route_status"] == "Rerouted"
    assert first["route"] != "W1 → C"


def test_no_vehicle_exceeds_capacity():
    plan = _plan()
    caps = {v["id"]: v["capacity"] for v in d.VEHICLES}
    for dl in plan["deliveries"]:
        assert load_units(dl["supplies"]) <= caps[dl["vehicle"]]


def test_warehouse_stock_is_respected():
    plan = _plan()
    for w in d.WAREHOUSES:
        for r in ("food", "water", "medical"):
            used = sum(dl["supplies"][r] for dl in plan["deliveries"] if dl["from_warehouse"] == w["id"])
            assert used <= w["stock"][r]


def test_each_vehicle_used_at_most_once():
    plan = _plan()
    ids = [dl["vehicle"] for dl in plan["deliveries"]]
    assert len(ids) == len(set(ids))


def test_shortfall_is_reported_not_hidden():
    plan = _plan()
    assert "B" in [u["village_id"] for u in plan["unserved"]]


def test_unreachable_village_gets_no_delivery():
    plan = _plan(blocked=[{"id": "R1"}, {"id": "R6"}, {"id": "R7"}])  # all roads into C
    assert all(dl["village_id"] != "C" for dl in plan["deliveries"])
    assert "C" in [u["village_id"] for u in plan["unserved"]]


def test_no_vehicles_means_everything_unserved():
    plan = _plan(vehicles=[])
    assert plan["deliveries"] == []
    assert len(plan["unserved"]) == 3