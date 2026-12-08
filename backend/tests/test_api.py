import os

os.environ["AEGIS_API_KEY"] = "test-key"

from fastapi.testclient import TestClient  # noqa: E402

import main  # noqa: E402

main.API_KEY = "test-key"
client = TestClient(main.app)


def test_health_is_public():
    assert client.get("/api/health").status_code == 200


def test_simulate_rejects_missing_key():
    assert client.post("/api/simulate").status_code == 401


def test_simulate_rejects_wrong_key():
    assert client.post("/api/simulate", headers={"X-API-Key": "nope"}).status_code == 401


def test_simulate_with_key_returns_plan():
    r = client.post("/api/simulate", headers={"X-API-Key": "test-key"})
    assert r.status_code == 200
    assert r.json()["plan"]["requires_approval"] is True


def test_simulate_re_evaluates_an_additional_blocked_road():
    r = client.post(
        "/api/simulate",
        headers={"X-API-Key": "test-key"},
        json={"additional_blocked_road_ids": ["R2"]},
    )
    assert r.status_code == 200
    result = r.json()
    assert "R2" in [road["id"] for road in result["map"]["blocked_roads"]]
    assert any(delivery["route_status"] == "Rerouted" for delivery in result["deliveries"])


def test_simulate_rejects_unknown_road_id():
    r = client.post(
        "/api/simulate",
        headers={"X-API-Key": "test-key"},
        json={"additional_blocked_road_ids": ["unknown"]},
    )
    assert r.status_code == 422