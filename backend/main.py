from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from data import sample_data

app = FastAPI(title="AEGIS API")

# Only the local frontend may call this API from a browser
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)


@app.get("/api/health")
def health():
    return {"status": "ok", "service": "aegis-backend"}


@app.get("/api/scenario")
def scenario():
    return {
        "emergency": sample_data.EMERGENCY,
        "villages": sample_data.VILLAGES,
        "warehouses": sample_data.WAREHOUSES,
        "vehicles": sample_data.VEHICLES,
        "blocked_roads": sample_data.BLOCKED_ROADS,
    }