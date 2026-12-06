from fastapi.testclient import TestClient
from src.main import app
from src.engine import assess, estimate

client = TestClient(app)
GOOD = {"crack_pct": 5, "potholes_per_km": 0, "rut_mm": 2, "age_years": 2, "aadt": 500}
BAD = {"crack_pct": 80, "potholes_per_km": 25, "rut_mm": 25, "age_years": 15, "aadt": 12000}

def test_good_road_low_priority():
    assert assess(**GOOD).priority == "Low"

def test_bad_road_urgent():
    r = assess(**BAD)
    assert r.priority == "Urgent" and r.condition == "Critical"

def test_estimate_math():
    e = estimate(1000, 7, "asphalt", "Good")
    assert e["area_sqm"] == 7000 and e["estimated_cost_bdt"] == 7000 * 850

def test_api_assess_and_estimate():
    assert client.get("/health").json()["status"] == "ok"
    assert client.post("/assess", json=BAD).json()["priority"] == "Urgent"
    assert client.post("/estimate", json={"length_m": 100, "width_m": 5, "surface": "gravel", "condition": "Fair"}).status_code == 200
