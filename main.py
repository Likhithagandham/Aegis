from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
title="AEGIS",
description="Autonomous Emergency Response System",
version="1.0.0"
)

app.add_middleware(
CORSMiddleware,
allow_origins=["http://localhost:5173"],
allow_credentials=True,
allow_methods=[""],
allow_headers=[""],
)

@app.get("/")
def home():
return {"message": "AEGIS Emergency Response System"}

@app.get("/health")
def health():
return {"status": "operational"}

@app.get("/api/dashboard")
def dashboard():
return {
"emergency": {
"type": "Flood",
"severity": "Critical",
"affected_villages": 3
},
"supplies": {
"food_packets": 500,
"water_units": 800,
"medical_kits": 120
},
"vehicles": {
"total": 8,
"available": 6,
"dispatched": 2
}
}
