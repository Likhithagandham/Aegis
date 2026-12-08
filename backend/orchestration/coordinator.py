"""Coordinator: runs the agents in order, passes structured outputs between
them, and builds one response plan. Dispatch always needs human approval."""
import logging

from agents.inventory_agent import run_inventory_agent
from agents.logistics_agent import run_logistics_agent
from agents.route_agent import run_route_agent
from agents.weather_agent import run_weather_agent

log = logging.getLogger("aegis.coordinator")


def _weather(state):
    s = state["scenario"]
    return {"weather": run_weather_agent(s["emergency"], s["villages"], s["weather"])}


def _inventory(state):
    s = state["scenario"]
    risk = {a["village_id"]: a["risk_level"] for a in state["weather"]["assessments"]}
    # Weather Agent's risk level becomes each village's priority downstream
    villages = [{**v, "severity": risk.get(v["id"], v["severity"])} for v in s["villages"]]
    return {"inventory": run_inventory_agent(villages, s["warehouses"])}


def _route(state):
    s = state["scenario"]
    return {"routes": run_route_agent(s["villages"], s["warehouses"], s["roads"], s["blocked_roads"])}


def _logistics(state):
    s = state["scenario"]
    return {"logistics": run_logistics_agent(
        state["inventory"], state["routes"], s["vehicles"], s["warehouses"])}


def _short(state):
    w = state["weather"]
    return f"Overall risk {w['overall_risk']}; {len(w['urgent_village_ids'])} urgent village(s)"


def _inv_summary(state):
    inv = state["inventory"]
    if not inv["has_shortage"]:
        return "Stock sufficient for all villages"
    gaps = ", ".join(f"{r} {n}" for r, n in inv["shortages"].items() if n)
    return f"Shortages found: {gaps}"


def _route_summary(state):
    routes = state["routes"]["routes"]
    rerouted = sum(r["status"] == "Rerouted" for r in routes)
    unreachable = sum(r["status"] == "Unreachable" for r in routes)
    return f"{rerouted} rerouted, {unreachable} unreachable of {len(routes)} routes"


def _log_summary(state):
    lg = state["logistics"]
    return f"{len(lg['deliveries'])} deliveries planned; {len(lg['unserved'])} village(s) with unmet needs"


STEPS = [
    ("weather", "Weather Agent", _weather, _short),
    ("inventory", "Inventory Agent", _inventory, _inv_summary),
    ("route", "Route Agent", _route, _route_summary),
    ("logistics", "Logistics Agent", _logistics, _log_summary),
]


def _build_plan(state) -> dict:
    inv, lg = state["inventory"], state["logistics"]
    warnings = []
    if inv["has_shortage"]:
        gaps = ", ".join(f"{r} {n}" for r, n in inv["shortages"].items() if n)
        warnings.append(f"Total supplies fall short of need: {gaps}")
    for d in lg["deliveries"]:
        if d["route_status"] == "Rerouted":
            warnings.append(f"{d['id']} to {d['destination']} is rerouted around a blocked road")
    for u in lg["unserved"]:
        unmet = ", ".join(f"{r} {n}" for r, n in u["unmet"].items() if n)
        warnings.append(f"{u['village_name']} has unmet needs ({unmet})")
    return {
        "emergency_id": state["weather"]["emergency_id"],
        "overall_risk": state["weather"]["overall_risk"],
        "deliveries": lg["deliveries"],
        "unserved": lg["unserved"],
        "warnings": warnings,
        "requires_approval": True,
        "data_source": "Simulated",
    }


def run_pipeline(scenario: dict) -> dict:
    state = {"scenario": scenario}
    agents = [{"id": i, "name": n, "state": "Idle", "task": "Waiting"} for i, n, _, _ in STEPS]
    failed = False

    for agent, (_, _, fn, summarize) in zip(agents, STEPS):
        if failed:
            agent["task"] = "Skipped: an earlier agent failed"
            continue
        try:
            state.update(fn(state))
            agent["state"], agent["task"] = "Done", summarize(state)
        except Exception as exc:  # report the failure, keep the real error in server logs
            log.exception("%s failed", agent["name"])
            failed = True
            agent["state"], agent["task"] = "Failed", f"Failed: {type(exc).__name__}"

    coordinator = {"id": "coordinator", "name": "Coordinator"}
    if failed:
        coordinator.update(state="Failed", task="No plan: an agent failed")
        plan = None
    else:
        plan = _build_plan(state)
        coordinator.update(state="Done", task="Plan ready, awaiting human approval")

    return {
        "agents": [*agents, coordinator],
        "deliveries": plan["deliveries"] if plan else [],
        "plan": plan,
    }


def run_pipeline_graph(scenario: dict) -> dict:
    from orchestration.graph import GRAPH

    state = GRAPH.invoke({"scenario": scenario})
    agents = [
        {
            "id": agent_id,
            "name": name,
            **state.get("agents", {}).get(agent_id, {"state": "Idle", "task": "Waiting"}),
        }
        for agent_id, name, _, _ in STEPS
    ]
    if state.get("failed"):
        coordinator = {"id": "coordinator", "name": "Coordinator", "state": "Failed", "task": "No plan: an agent failed"}
        plan = None
    else:
        plan = _build_plan(state)
        coordinator = {"id": "coordinator", "name": "Coordinator", "state": "Done", "task": "Plan ready, awaiting human approval"}

    return {
        "agents": [*agents, coordinator],
        "deliveries": plan["deliveries"] if plan else [],
        "plan": plan,
    }