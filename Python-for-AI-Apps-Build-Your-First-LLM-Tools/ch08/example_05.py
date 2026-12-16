from __future__ import annotations
import hmac
import os
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.testclient import TestClient

secured_app = FastAPI(title="SupportPulse Secured API")
secured_app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://supportpulse.example.com"],
    allow_methods=["POST", "GET"],
    allow_headers=["X-API-Key", "Content-Type"],
)

def verify_api_key(x_api_key: str = Header(default="")) -> None:
    expected = os.getenv("SUPPORTPULSE_API_KEY", "dev-secret-key")
    if not hmac.compare_digest(x_api_key, expected):
        raise HTTPException(status_code=401, detail="Invalid or missing X-API-Key")

@secured_app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}

@secured_app.post("/v1/triage", dependencies=[Depends(verify_api_key)])
def protected_triage() -> dict[str, str]:
    return {"status": "accepted"}

if __name__ == "__main__":
    client = TestClient(secured_app)
    print("No key   ->", client.post("/v1/triage").status_code)
    print("Good key ->", client.post("/v1/triage", headers={"X-API-Key": "dev-secret-key"}).status_code)
