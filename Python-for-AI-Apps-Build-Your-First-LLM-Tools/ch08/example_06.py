from __future__ import annotations
import json
from fastapi.testclient import TestClient
from api_server import app
from json_logger import RequestLog, emit_log

def verify_release_candidate() -> None:
    client = TestClient(app)
    health = client.get("/health")
    assert health.status_code == 200 and health.json()["status"] == "ok"

    resp = client.post("/v1/triage", json={
        "ticket_id": "TCK-9901",
        "text": "Customer charged twice on invoice ORD-90421.",
    })
    assert resp.status_code == 200
    body = resp.json()
    assert body["category"] == "billing"
    assert body["requires_human"] is True

    emit_log(RequestLog(
        severity="INFO",
        request_id="smoke-001",
        path="/v1/triage",
        status_code=resp.status_code,
        latency_ms=body["latency_ms"],
        ticket_id=body["ticket_id"],
        mode=body["mode"],
    ))
    print("E2E RELEASE CHECK: PASSED ->", json.dumps(body))

if __name__ == "__main__":
    verify_release_candidate()
