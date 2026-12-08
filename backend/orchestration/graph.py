"""LangGraph version of the pipeline.

Each node wraps one agent step (state -> updates). A node that raises is
recorded in `failed`, and every later node is skipped, mirroring the plain
pipeline's behaviour.
"""
import logging
from typing import Any, TypedDict

from langgraph.graph import END, START, StateGraph

from orchestration.coordinator import STEPS

log = logging.getLogger("aegis.graph")


class PipelineState(TypedDict, total=False):
    scenario: dict
    weather: dict
    inventory: dict
    routes: dict
    logistics: dict
    agents: dict[str, dict[str, Any]]  # per-agent state and task text
    failed: bool


def _make_node(agent_id: str, name: str, fn, summarize):
    def node(state: PipelineState) -> dict:
        agents = {**state.get("agents", {})}
        if state.get("failed"):
            agents[agent_id] = {"state": "Idle", "task": "Skipped: an earlier agent failed"}
            return {"agents": agents}
        try:
            updates = fn(state)
            merged = {**state, **updates}
            agents[agent_id] = {"state": "Done", "task": summarize(merged)}
            return {**updates, "agents": agents}
        except Exception as exc:
            log.exception("%s failed", name)
            agents[agent_id] = {"state": "Failed", "task": f"Failed: {type(exc).__name__}"}
            return {"agents": agents, "failed": True}

    return node


def build_graph():
    g = StateGraph(PipelineState)
    previous = START
    for agent_id, name, fn, summarize in STEPS:
        g.add_node(agent_id, _make_node(agent_id, name, fn, summarize))
        g.add_edge(previous, agent_id)
        previous = agent_id
    g.add_edge(previous, END)
    return g.compile()


GRAPH = build_graph()