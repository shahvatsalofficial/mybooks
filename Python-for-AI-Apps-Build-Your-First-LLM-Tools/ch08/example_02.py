from fastapi.testclient import TestClient
from api_server import app

client = TestClient(app)

def run_smoke_tests() -> None:
    r_health = client.get("/health")
    assert r_health.status_code == 200
    print("GET /health ->", r_health.json())

    r_ok = client.post("/v1/triage", json={
        "ticket_id": "TCK-8821",
        "text": "SAML SSO fails with 403 after certificate rotation.",
    })
    assert r_ok.status_code == 200
    print("POST /v1/triage (valid) ->", r_ok.json())

    r_bad = client.post("/v1/triage", json={"ticket_id": "T", "text": "hi"})
    assert r_bad.status_code == 422
    print("POST /v1/triage (invalid) -> HTTP", r_bad.status_code)

if __name__ == "__main__":
    run_smoke_tests()
