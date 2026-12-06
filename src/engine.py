"""Local-heuristic road engineering logic.

Distress is scored from measurable features (no black-box model):
crack density, pothole count, rut depth, age, traffic (AADT).
Priority = weighted score 0-100. Cost = area x rate x condition factor.
"""
from dataclasses import dataclass

RATES_BDT_PER_SQM = {"asphalt": 850, "concrete": 1400, "gravel": 320}
CONDITION_FACTOR = {"Good": 1.0, "Fair": 1.25, "Poor": 1.6, "Critical": 2.1}

@dataclass
class Assessment:
    distress: str
    condition: str
    priority_score: float
    priority: str
    recommendation: str

def assess(crack_pct: float, potholes_per_km: int, rut_mm: float,
           age_years: int, aadt: int) -> Assessment:
    # Weighted distress score 0-100
    score = (min(crack_pct, 100) * 0.35 + min(potholes_per_km * 4, 40) * 0.30
             + min(rut_mm * 2, 30) * 0.20 + min(age_years * 1.5, 15) * 0.10
             + min(aadt / 1000, 10) * 0.05)
    score = round(min(100, score), 1)
    if score >= 45:
        distress, condition, prio = "Pothole / structural failure", "Critical", "Urgent"
    elif score >= 30:
        distress, condition, prio = "Cracking + rutting", "Poor", "High"
    elif score >= 15:
        distress, condition, prio = "Surface cracking", "Fair", "Medium"
    else:
        distress, condition, prio = "Minor wear", "Good", "Low"
    rec = {"Urgent": "Full-depth repair / resurfacing within 30 days.",
           "High": "Patch potholes + overlay within 3 months.",
           "Medium": "Crack sealing + routine maintenance.",
           "Low": "Monitor annually; routine maintenance."}[prio]
    return Assessment(distress, condition, score, prio, rec)

def estimate(length_m: float, width_m: float, surface: str, condition: str) -> dict:
    area = length_m * width_m
    rate = RATES_BDT_PER_SQM.get(surface, 850)
    total = round(area * rate * CONDITION_FACTOR.get(condition, 1.0), 2)
    return {"length_m": length_m, "width_m": width_m, "area_sqm": area,
            "surface": surface, "rate_bdt_per_sqm": rate,
            "condition_factor": CONDITION_FACTOR.get(condition, 1.0),
            "estimated_cost_bdt": total}
