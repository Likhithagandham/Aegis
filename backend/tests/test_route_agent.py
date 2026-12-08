from agents.route_agent import run_route_agent
from data import sample_data as d


def _routes(blocked):
    result = run_route_agent(d.VILLAGES, d.WAREHOUSES, d.ROADS, blocked)
    return {(r["warehouse_id"], r["village_id"]): r for r in result["routes"]}, result


def test_blocked_road_is_avoided():
    routes, _ = _routes(d.BLOCKED_ROADS)
    w1_c = routes[("W1", "C")]
    assert w1_c["path"] != ["W1", "C"]
    assert w1_c["status"] == "Rerouted"
    assert w1_c["path"][0] == "W1" and w1_c["path"][-1] == "C"


def test_unaffected_route_is_clear():
    routes, _ = _routes(d.BLOCKED_ROADS)
    assert routes[("W1", "A")]["status"] == "Clear"
    assert routes[("W2", "C")]["status"] == "Clear"


def test_no_blockages_means_all_clear():
    routes, result = _routes([])
    assert all(r["status"] == "Clear" for r in routes.values())
    assert result["unreachable"] == []


def test_unreachable_when_every_road_to_village_is_blocked():
    blocked = [{"id": "R1"}, {"id": "R6"}, {"id": "R7"}]  # all roads into C
    routes, result = _routes(blocked)
    assert routes[("W1", "C")]["status"] == "Unreachable"
    assert routes[("W1", "C")]["path"] is None
    assert ("W2", "C") in result["unreachable"]