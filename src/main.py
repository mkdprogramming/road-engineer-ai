"""FastAPI app for Road Engineer AI."""
import os
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from src.engine import assess, estimate

app = FastAPI(title="Road Engineer AI", version="1.0.0",
              description="Pavement distress assessment + cost estimation (local heuristic).")

class AssessIn(BaseModel):
    crack_pct: float = Field(..., ge=0, le=100)
    potholes_per_km: int = Field(..., ge=0)
    rut_mm: float = Field(..., ge=0)
    age_years: int = Field(..., ge=0)
    aadt: int = Field(..., ge=0)

class EstimateIn(BaseModel):
    length_m: float = Field(..., gt=0)
    width_m: float = Field(..., gt=0)
    surface: str = "asphalt"
    condition: str = "Fair"

@app.get("/health")
def health():
    return {"status": "ok", "service": "road-engineer-ai", "mode": "local-heuristic"}

@app.post("/assess")
def assess_road(inp: AssessIn):
    return assess(inp.crack_pct, inp.potholes_per_km, inp.rut_mm, inp.age_years, inp.aadt).__dict__

@app.post("/estimate")
def estimate_cost(inp: EstimateIn):
    return estimate(inp.length_m, inp.width_m, inp.surface, inp.condition)

@app.get("/dashboard")
def dashboard():
    return FileResponse(os.path.join(os.path.dirname(__file__), "..", "static", "index.html"))

@app.get("/")
def root():
    return {"message": "Road Engineer AI — see /docs or /dashboard"}
