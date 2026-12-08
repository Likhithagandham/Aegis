from agents.inventory_agent import run_inventory_agent
from data import sample_data


def _run():
    return run_inventory_agent(sample_data.VILLAGES, sample_data.WAREHOUSES)


def test_detects_shortages():
    result = _run()
    assert result["has_shortage"] is True
    assert result["shortages"] == {"food": 200, "water": 200, "medical": 30}


def test_critical_village_served_first():
    allocations = {a["village_id"]: a for a in _run()["allocations"]}
    assert allocations["C"]["fully_supplied"] is True   # Critical
    assert allocations["A"]["fully_supplied"] is True   # Severe
    assert allocations["B"]["fully_supplied"] is False  # Moderate takes the shortfall
    assert allocations["B"]["allocated"]["food"] == 100


def test_never_allocates_more_than_available():
    result = _run()
    for r in ("food", "water", "medical"):
        total = sum(a["allocated"][r] for a in result["allocations"])
        assert total <= result["available"][r]


def test_sufficient_stock_has_no_shortage():
    rich = [{**w, "stock": {"food": 5000, "water": 9000, "medical": 500}}
            for w in sample_data.WAREHOUSES]
    result = run_inventory_agent(sample_data.VILLAGES, rich)
    assert result["has_shortage"] is False
    assert all(a["fully_supplied"] for a in result["allocations"])


def test_no_villages_returns_empty_plan():
    result = run_inventory_agent([], sample_data.WAREHOUSES)
    assert result["allocations"] == []
    assert result["has_shortage"] is False