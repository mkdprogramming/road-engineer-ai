# 🛣️ Road Engineer AI

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-009688?logo=fastapi&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)
![CI](https://img.shields.io/badge/GitHub%20Actions-CI passing-2088FF?logo=githubactions&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

AI-assisted pavement assessment for engineers: feed in **crack %, potholes/km, rut depth, age and traffic (AADT)** and get a distress type, condition, maintenance **priority score (0–100)** and a repair recommendation — plus a **BDT cost estimate** for resurfacing.

All logic is a transparent local heuristic (weighted scoring, no black box, no API key). An optional `OPENAI_API_KEY` hook is reserved for natural-language report generation.

## ✨ Features

- 🧠 Pavement distress classifier — Minor wear / Surface cracking / Cracking + rutting / Structural failure
- 🎯 Priority score 0–100 → Low / Medium / High / Urgent, with recommendation
- 💰 Cost estimator — area × surface rate (asphalt/concrete/gravel) × condition factor, in BDT
- 📊 Simple HTML dashboard at `GET /dashboard` (no frontend build needed)
- 🐳 Docker + docker-compose, GitHub Actions CI

## 🏗️ Architecture

```text
Dashboard / API client ──► FastAPI (src/main.py)
                               ├─ POST /assess   → src/engine.assess()   weighted score
                               └─ POST /estimate → src/engine.estimate()  area × rate × factor
```

## 🛠️ Tech Stack

| Layer | Tech |
|---|---|
| API | FastAPI, Uvicorn, Pydantic |
| AI (local) | Weighted heuristic scoring |
| Frontend | Plain HTML/JS dashboard in `static/` |
| DevOps | Docker, docker-compose, GitHub Actions |
| Tests | pytest + TestClient |

## 🚀 Quickstart

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn src.main:app --reload
# Dashboard: http://localhost:8000/dashboard  ·  API docs: /docs
```

Docker:

```bash
docker build -t road-engineer-ai .
docker run -p 8000:8000 road-engineer-ai
# or: docker compose up
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/health` | Health check |
| `POST` | `/assess` | `{crack_pct, potholes_per_km, rut_mm, age_years, aadt}` → distress, condition, priority |
| `POST` | `/estimate` | `{length_m, width_m, surface, condition}` → area + cost in BDT |
| `GET` | `/dashboard` | HTML dashboard |
| `GET` | `/docs` | Swagger UI |

Example:

```bash
curl -X POST http://localhost:8000/assess -H 'Content-Type: application/json' \
  -d '{"crack_pct":80,"potholes_per_km":25,"rut_mm":25,"age_years":15,"aadt":12000}'
# {"distress":"Pothole / structural failure","condition":"Critical","priority_score":...,"priority":"Urgent",...}

curl -X POST http://localhost:8000/estimate -H 'Content-Type: application/json' \
  -d '{"length_m":1000,"width_m":7,"surface":"asphalt","condition":"Fair"}'
# {"area_sqm":7000,"estimated_cost_bdt":7437500.0,...}
```

## 🖼️ Screenshots

> _Add a screenshot of `/dashboard` here — `docs/screenshot.png`_

## 📁 Project Structure

```text
road-engineer-ai/
├── src/main.py      # FastAPI app
├── src/engine.py    # assess() + estimate()
├── static/index.html # dashboard
├── tests/test_road.py
├── Dockerfile  docker-compose.yml  .env.example
└── .github/workflows/ci.yml
```

## 🗺️ Roadmap

- [ ] Photo-based crack detection (CV model)
- [ ] GIS map of assessed segments
- [ ] PDF inspection report export

## 📄 License

MIT — see [LICENSE](LICENSE).

---

Built by **Md Muktadir Rahman** — AI Software Engineer | DevOps · Dhaka, Bangladesh 🇧🇩
