"""Route Agent: shortest safe route from each warehouse to each village.

Pure function: no I/O, no AI model. Blocked roads are excluded from the graph.
A route is "Rerouted" if the best path differs from the best path with no
blockages, and "Unreachable" if no safe path exists.
"""
import heapq
from math import asin, cos, radians, sin, sqrt


def _km(a: dict, b: dict) -> float:
    """Haversine distance in km between two nodes with lat/lng."""
    dlat, dlng = radians(b["lat"] - a["lat"]), radians(b["lng"] - a["lng"])
    h = sin(dlat / 2) ** 2 + cos(radians(a["lat"])) * cos(radians(b["lat"])) * sin(dlng / 2) ** 2
    return 6371 * 2 * asin(sqrt(h))


def _shortest(start: str, goal: str, graph: dict):
    """Dijkstra. Returns (distance, path) or (None, None) if unreachable."""
    queue = [(0.0, start, [start])]
    seen = set()
    while queue:
        dist, node, path = heapq.heappop(queue)
        if node == goal:
            return dist, path
        if node in seen:
            continue
        seen.add(node)
        for nxt, w in graph.get(node, []):
            if nxt not in seen:
                heapq.heappush(queue, (dist + w, nxt, path + [nxt]))
    return None, None


def _build_graph(roads: list[dict], nodes: dict, blocked_ids: set) -> dict:
    graph: dict = {}
    for r in roads:
        if r["id"] in blocked_ids:
            continue
        w = _km(nodes[r["from"]], nodes[r["to"]])
        graph.setdefault(r["from"], []).append((r["to"], w))
        graph.setdefault(r["to"], []).append((r["from"], w))
    return graph


def run_route_agent(villages, warehouses, roads, blocked_roads) -> dict:
    nodes = {n["id"]: n for n in [*villages, *warehouses]}
    blocked_ids = {r["id"] for r in blocked_roads}
    open_graph = _build_graph(roads, nodes, blocked_ids)
    full_graph = _build_graph(roads, nodes, set())

    routes = []
    for w in warehouses:
        for v in villages:
            dist, path = _shortest(w["id"], v["id"], open_graph)
            _, normal_path = _shortest(w["id"], v["id"], full_graph)
            if path is None:
                status = "Unreachable"
            elif path != normal_path:
                status = "Rerouted"
            else:
                status = "Clear"
            routes.append({
                "warehouse_id": w["id"],
                "village_id": v["id"],
                "path": path,
                "distance_km": round(dist, 1) if dist is not None else None,
                "status": status,
            })

    return {
        "blocked_road_ids": sorted(blocked_ids),
        "routes": routes,
        "unreachable": [
            (r["warehouse_id"], r["village_id"]) for r in routes if r["status"] == "Unreachable"
        ],
    }