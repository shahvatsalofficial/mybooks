from __future__ import annotations
import os
import time
from typing import Literal
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="SupportPulse API", version="1.0.0")

class TriageRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    ticket_id: str = Field(min_length=3, max_length=40)
    text: str = Field(min_length=5, max_length=8000)

class TriageResponse(BaseModel):
    ticket_id: str
    category: Literal["billing", "auth", "bug", "feature"]
    priority: Literal["low", "medium", "high", "critical"]
    requires_human: bool
    mode: str
    latency_ms: float

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "mock_mode": os.getenv("SUPPORTPULSE_MOCK", "1")}

@app.post("/v1/triage", response_model=TriageResponse)
def triage_ticket(payload: TriageRequest) -> TriageResponse:
    t0 = time.perf_counter()
    lower = payload.text.lower()
    if "sso" in lower or "saml" in lower:
        cat, pri, human = "auth", "critical", True
    elif "charged" in lower or "invoice" in lower:
        cat, pri, human = "billing", "high", True
    elif "500" in lower or "crash" in lower:
        cat, pri, human = "bug", "high", False
    else:
        cat, pri, human = "feature", "low", False

    mode = "mock" if os.getenv("SUPPORTPULSE_MOCK", "1") == "1" else "live"
    if mode == "live" and not os.getenv("OPENAI_API_KEY"):
        raise HTTPException(status_code=503, detail="OPENAI_API_KEY not configured")

    return TriageResponse(
        ticket_id=payload.ticket_id,
        category=cat,
        priority=pri,
        requires_human=human,
        mode=mode,
        latency_ms=round((time.perf_counter() - t0) * 1000, 3),
    )
