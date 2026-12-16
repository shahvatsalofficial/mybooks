from __future__ import annotations
import json
import time
import uuid
from dataclasses import dataclass

@dataclass(frozen=True)
class RequestLog:
    severity: str
    request_id: str
    path: str
    status_code: int
    latency_ms: float
    ticket_id: str
    mode: str

def emit_log(entry: RequestLog) -> str:
    payload = {
        "severity": entry.severity,
        "request_id": entry.request_id,
        "path": entry.path,
        "status_code": entry.status_code,
        "latency_ms": entry.latency_ms,
        "ticket_id": entry.ticket_id,
        "mode": entry.mode,
    }
    line = json.dumps(payload, separators=(",", ":"))
    print(line)
    return line

if __name__ == "__main__":
    t0 = time.perf_counter()
    req_id = uuid.uuid4().hex[:10]
    elapsed = round((time.perf_counter() - t0) * 1000, 3)
    emit_log(RequestLog(
        severity="INFO",
        request_id=req_id,
        path="/v1/triage",
        status_code=200,
        latency_ms=elapsed,
        ticket_id="TCK-8821",
        mode="mock",
    ))
