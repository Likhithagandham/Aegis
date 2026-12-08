from agents.weather_agent import run_weather_agent
from data import sample_data as d
from orchestration.coordinator import run_pipeline


def test_weather_levels_match_scenario():
    out = run_weather_agent(d.EMERGENCY, d.VILLAGES, d.WEATHER)
    levels = {a["village_id"]: a["risk_level"] for a in out["assessments"]}
    assert levels == {"A": "Severe", "B": "Moderate", "C": "Critical"}
    assert out["overall_risk"] == "Critical"
    assert out["urgent_village_ids"] == ["C"]


def test_rain_only_escalates_when_heavy_and_worsening():
    rain = {**d.WEATHER, "rainfall_mm_24h": {"A": 200, "B": 0, "C": 0}}
    a = next(x for x in run_weather_agent(d.EMERGENCY, d.VILLAGES, rain)["assessments"] if x["village_id"] == "A")
    assert a["risk_level"] == "Critical"
    calm = {**rain, "worsening": False}
    a = next(x for x in run_weather_agent(d.EMERGENCY, d.VILLAGES, calm)["assessments"] if x["village_id"] == "A")
    assert a["risk_level"] == "Severe"


def test_full_pipeline_produces_plan_needing_approval():
    result = run_pipeline(d.build_scenario())
    assert all(a["state"] == "Done" for a in result["agents"])
    assert len(result["agents"]) == 5
    assert result["plan"]["requires_approval"] is True
    assert result["deliveries"][0]["destination"] == "Village C"
    assert all(dl["status"] == "Pending" for dl in result["deliveries"])
    assert result["plan"]["warnings"]  # shortages and unmet needs are flagged


def test_weather_output_changes_delivery_priority():
    s = d.build_scenario()
    s["weather"]["rainfall_mm_24h"] = {"A": 300, "B": 0, "C": 0}
    result = run_pipeline(s)
    assert result["deliveries"][0]["destination"] == "Village A"


def test_agent_failure_is_reported_and_stops_pipeline():
    s = d.build_scenario()
    for v in s["villages"]:
        del v["needs"]  # Inventory Agent will raise
    result = run_pipeline(s)
    states = {a["id"]: a["state"] for a in result["agents"]}
    assert states["weather"] == "Done"
    assert states["inventory"] == "Failed"
    assert states["route"] == "Idle" and states["logistics"] == "Idle"
    assert states["coordinator"] == "Failed"
    assert result["plan"] is None and result["deliveries"] == []