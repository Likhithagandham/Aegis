from data import sample_data as d
from orchestration.coordinator import run_pipeline, run_pipeline_graph


def test_graph_matches_plain_pipeline():
    assert run_pipeline_graph(d.build_scenario()) == run_pipeline(d.build_scenario())


def test_graph_reports_agent_failure():
    s = d.build_scenario()
    for v in s["villages"]:
        del v["needs"]
    result = run_pipeline_graph(s)
    states = {a["id"]: a["state"] for a in result["agents"]}
    assert states["weather"] == "Done"
    assert states["inventory"] == "Failed"
    assert states["route"] == "Idle" and states["logistics"] == "Idle"
    assert result["plan"] is None