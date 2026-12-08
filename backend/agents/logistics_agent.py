"""Logistics Agent: assigns vehicles to deliveries.

Pure function: no I/O, no AI model. Consumes the Inventory Agent's allocations
and the Route Agent's routes. One trip per vehicle, loaded only from the stock
of the warehouse it starts at. Anything it cannot deliver is reported in
"unserved".
"""

RESOURCES = ("food", "water", "medical")
LOAD_ORDER = ("medical", "food", "water")
WATER_L_PER_UNIT = 10  # 10 L of water counts as 1 capacity unit


def _per_unit(resource: str) -> int:
    return WATER_L_PER_UNIT if resource == "water" else 1


def load_units(load: dict) -> int:
    return sum(load[r] // _per_unit(r) for r in RESOURCES)


def _build_load(need: dict, stock: dict, capacity: int) -> dict:
    load = {r: 0 for r in RESOURCES}
    free = capacity
    for r in LOAD_ORDER:
        per = _per_unit(r)
        amount = min(need[r], stock[r], free * per)
        amount = (amount // per) * per  # whole units only
        load[r] = amount
        free -= amount // per
    return load


def run_logistics_agent(inventory_result, route_result, vehicles, warehouses) -> dict:
    stock = {w["id"]: dict(w["stock"]) for w in warehouses}
    routes = {(r["warehouse_id"], r["village_id"]): r for r in route_result["routes"]}
    free_vehicles = [v for v in vehicles if v["status"] == "Available"]

    deliveries, unserved = [], []

    for alloc in inventory_result["allocations"]:  # already in priority order
        vid = alloc["village_id"]
        need = dict(alloc["allocated"])

        while any(need.values()):
            candidates = [
                v for v in free_vehicles
                if v["location"] in stock and routes.get((v["location"], vid), {}).get("path")
            ]
            candidates.sort(
                key=lambda v: (-v["capacity"], routes[(v["location"], vid)]["distance_km"])
            )

            chosen = None
            for v in candidates:
                load = _build_load(need, stock[v["location"]], v["capacity"])
                if any(load.values()):
                    chosen = (v, load)
                    break
            if chosen is None:
                break

            v, load = chosen
            route = routes[(v["location"], vid)]
            for r in RESOURCES:
                need[r] -= load[r]
                stock[v["location"]][r] -= load[r]
            free_vehicles.remove(v)

            deliveries.append({
                "id": f"DEL-{len(deliveries) + 1:03d}",
                "vehicle": v["id"],
                "from_warehouse": v["location"],
                "destination": alloc["village_name"],
                "village_id": vid,
                "supplies": load,
                "load_units": load_units(load),
                "route": " → ".join(route["path"]),
                "path": route["path"],
                "route_status": route["status"],
                "status": "Pending",  # waits for human approval
            })

        if any(need.values()):
            unserved.append({
                "village_id": vid,
                "village_name": alloc["village_name"],
                "unmet": need,
                "reason": "No available vehicle with a safe route, capacity and stock",
            })

    return {
        "deliveries": deliveries,
        "unserved": unserved,
        "vehicles_unused": [v["id"] for v in free_vehicles],
    }