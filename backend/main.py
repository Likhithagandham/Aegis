import os
import secrets

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from data import sample_data  # noqa: E402
from orchestration.coordinator import run_pipeline  # noqa: E402

API_KEY = os.getenv("AEGIS_API_KEY", "")
ALLOWED_ORIGIN = os.getenv("ALLOWED_ORIGIN", "http://localhost:5173")

app = FastAPI(title="AEGIS API")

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
def simulate():
    return run_pipeline(sample_data.build_scenario())