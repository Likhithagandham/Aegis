import os
import secrets

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

load_dotenv()

from data import sample_data  # noqa: E402
from orchestration.coordinator import run_pipeline_graph  # noqa: E402

API_KEY = os.getenv("AEGIS_API_KEY", "")
ALLOWED_ORIGIN = os.getenv("ALLOWED_ORIGIN", "http://localhost:5173")

app = FastAPI(title="AEGIS API")


class SimulationRequest(BaseModel):
    additional_blocked_road_ids: list[str] = Field(default_factory=list)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[ALLOWED_ORIGIN],
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "X-API-Key"],
)


def require_api_key(x_api_key: str = Header(default="")):
    if not API_KEY or not secrets.compare_digest(x_api_key, API_KEY):
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "aegis-backend"}


@app.get("/api/scenario", dependencies=[Depends(require_api_key)])
def scenario():
    return {
        "emergency": sample_data.EMERGENCY,
        "villages": sample_data.VILLAGES,
        "warehouses": sample_data.WAREHOUSES,
        "vehicles": sample_data.VEHICLES,
        "blocked_roads": sample_data.BLOCKED_ROADS,
    }


@app.post("/api/simulate", dependencies=[Depends(require_api_key)])
def simulate(payload: SimulationRequest | None = None):
    scenario = sample_data.build_scenario()
    road_by_id = {road["id"]: road for road in scenario["roads"]}
    blocked_ids = {road["id"] for road in scenario["blocked_roads"]}
    for road_id in (payload or SimulationRequest()).additional_blocked_road_ids:
        road = road_by_id.get(road_id)
        if road is None:
            raise HTTPException(status_code=422, detail="Unknown road id")
        if road_id not in blocked_ids:
            scenario["blocked_roads"].append({
                **road,
                "name": f"Road {road['from']} to {road['to']}",
                "reason": "Newly reported blockage",
            })
            blocked_ids.add(road_id)

    result = run_pipeline_graph(scenario)
    result["map"] = {
        "villages": scenario["villages"],
        "warehouses": scenario["warehouses"],
        "roads": scenario["roads"],
        "blocked_roads": scenario["blocked_roads"],
    }
    return result