# AEGIS: Autonomous Emergency Governance & Intelligent Swarm

*One Network. Every Response. Every Life.*

AEGIS is a multi-agent system that coordinates emergency relief logistics during a disaster. Specialised agents assess risk, check inventory, evaluate safe routes and assign vehicles. A Coordinator combines their structured outputs into one response plan, and **a human must approve dispatch**.

> **All data in this prototype is simulated. Nothing is real-time, and no real vehicles are dispatched.**

## How it works

Emergency report → Weather Agent → Inventory Agent → Route Agent → Logistics Agent → Coordinator → Response plan → Human approval

| Agent | Responsibility |
|---|---|
| Weather | Combines reported severity and rainfall into a risk level per village |
| Inventory | Compares stock to needs, allocates by priority, flags shortages |
| Route | Finds shortest safe routes, avoiding blocked roads (Dijkstra) |
| Logistics | Assigns vehicles by capacity, stock and route safety; reports unmet needs |
| Coordinator | Runs the agents in order, passes outputs between them, builds the plan |

Agents exchange structured data: the Weather Agent's risk levels set the priority order used by Inventory and Logistics. If an agent fails, the pipeline reports it and stops instead of producing a partial plan.

## Tech stack

- Frontend: React, Vite, Tailwind CSS, Lucide, Recharts
- Backend: Python, FastAPI, pytest
- Planned: LangGraph orchestration, Ollama (local LLM), Google Maps Platform, Firestore, Cloud Run

## Run locally

Backend:

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install fastapi "uvicorn[standard]" pydantic python-dotenv pytest httpx
copy ..\.env.example .env      # then edit AEGIS_API_KEY
uvicorn main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
# create .env.local containing: VITE_API_KEY=<same value as AEGIS_API_KEY>
npm run dev
```

Open http://localhost:5173 and click **Run Flood Simulation**.

## Tests

```powershell
cd backend
python -m pytest -v
```

Covers each agent, the full pipeline, shortage and blocked-road scenarios, agent failure handling and API authentication.

## Security notes

- Secrets live in `.env` files that git ignores; `.env.example` shows the shape.
- The API requires an `X-API-Key` header (constant-time comparison); CORS allows only the configured origin.
- A key in frontend code is visible to anyone using the app, so this protects against casual misuse only. A production deployment would use real user authentication.

## Limitations

- Scenario, weather and road closures are simulated.
- Each vehicle makes one trip; there is no multi-trip scheduling.
- The map is currently a schematic, not Google Maps.