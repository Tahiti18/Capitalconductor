
# CapitalConductor Minimal Backend (FastAPI)

A crash-proof, Railway-friendly FastAPI API with three endpoints:
- `GET /health` — sanity check
- `POST /deck/unlock` — password gate (uses `LIVE_DECK_PASSWORD` env)
- `POST /analytics/track` — no-op event sink

## Run locally
```bash
python -m venv .venv && source .venv/bin/activate   # windows: .venv\Scripts\activate
pip install -r requirements.txt
export LIVE_DECK_PASSWORD=Conductor2025
uvicorn app.main:app --reload --port 8000
# open http://localhost:8000/health
```

## Deploy to Railway (no Docker overrides needed)
**Option A — Nixpacks (uses Procfile automatically)**
1. Push this folder to a new GitHub repo.
2. Railway → New → Deploy from GitHub → select the repo.
3. No special build config needed. Railway will detect Python + Procfile.
4. Variables → add `LIVE_DECK_PASSWORD` (optional).
5. Visit `https://<your-domain>/health`

**Option B — Docker (if you prefer)**
- Select “Dockerfile” as the build method; Railway will build from `Dockerfile`.
- Start command not required; container exposes port 8000.

## Endpoints
- `GET /health`
- `POST /deck/unlock` with JSON: `{ "password": "Conductor2025" }`
- `POST /analytics/track` with JSON: `{ "type": "deck_open", "id": "demo", "email": "x@y.com" }`
