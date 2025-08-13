
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os, time

app = FastAPI(title="CapitalConductor Minimal API", version="1.0.0")

class UnlockReq(BaseModel):
    password: str

class TrackReq(BaseModel):
    type: str = "ping"
    id: str | None = None
    email: str | None = None
    ts: int | None = None

@app.get("/health")
def health():
    return {"ok": True, "service": "cc-min-api", "ts": int(time.time())}

@app.post("/deck/unlock")
def deck_unlock(req: UnlockReq):
    expected = os.getenv("LIVE_DECK_PASSWORD", "Conductor2025")
    if req.password != expected:
        raise HTTPException(401, "Invalid password")
    return {"ok": True}

@app.post("/analytics/track")
def analytics_track(req: TrackReq):
    # No-op sink to keep things crash-proof. Logs are fine; no external calls.
    return {"ok": True, "received": req.dict()}
