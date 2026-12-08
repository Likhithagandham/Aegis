"""Inventory Agent: checks stock vs needs and allocates by village priority.

Pure function: no I/O, no AI model. Input and output are plain dicts so the
Coordinator can pass the result to other agents.
"""

RESOURCES = ("food", "water", "medical")
SEVERITY_RANK = {"Critical": 0, "Severe": 1, "Moderate": 2}


def run_inventory_agent(villages: list[dict], warehouses: list[dict]) -> dict:
    available = {r: sum(w["stock"][r] for w in warehouses) for r in RESOURCES}
    needed = {r: sum(v["needs"][r] for v in villages) for r in RESOURCES}
    shortages = {r: max(0, needed[r] - available[r]) for r in RESOURCES}

    # Most urgent first; larger population breaks ties
    ordered = sorted(
        villages,
        key=lambda v: (SEVERITY_RANK.get(v["severity"], 99), -v["population"]),
    )

    remaining = dict(available)
    allocations = []
    for v in ordered:
        allocated = {}
        for r in RESOURCES:
            give = min(v["needs"][r], remaining[r])
            remaining[r] -= give
            allocated[r] = give
        unmet = {r: v["needs"][r] - allocated[r] for r in RESOURCES}
        allocations.append({
            "village_id": v["id"],
            "village_name": v["name"],
            "severity": v["severity"],
            "allocated": allocated,
            "unmet": unmet,
            "fully_supplied": all(x == 0 for x in unmet.values()),
        })

    return {
        "needed": needed,
        "available": available,
        "shortages": shortages,
        "allocations": allocations,
        "has_shortage": any(s > 0 for s in shortages.values()),
    }