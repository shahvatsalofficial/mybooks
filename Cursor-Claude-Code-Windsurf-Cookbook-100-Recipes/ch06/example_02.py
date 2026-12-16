import hashlib
import hmac
import json
import time
import uuid
import pytest
import pytest_asyncio
from httpx import ASGITransport, AsyncClient
from redis.asyncio import Redis
from app.main import app
from app.db import get_session


def sign_payload(secret: str, body: bytes, ts: int | None = None) -> str:
    timestamp = ts or int(time.time())
    signed = f"{timestamp}.".encode("utf-8") + body
    digest = hmac.new(secret.encode("utf-8"), signed, hashlib.sha256).hexdigest()
    return f"t={timestamp},v1={digest}"


@pytest_asyncio.fixture
async def api_client(db_session, redis_url: str):
    app.state.webhook_secret = "whsec_test_9911"
    app.state.redis = Redis.from_url(redis_url)
    app.dependency_overrides[get_session] = lambda: db_session
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://testserver") as client:
        yield client
    app.dependency_overrides.clear()
    await app.state.redis.aclose()


@pytest.mark.asyncio
async def test_webhook_idempotent_replay(api_client: AsyncClient):
    payload = {
        "event_id": str(uuid.uuid4()),
        "tenant_id": "acme_corp",
        "event_type": "invoice.paid",
        "payload": {"amount_cents": 4900},
    }
    raw_body = json.dumps(payload).encode("utf-8")
    headers = {
        "Content-Type": "application/json",
        "X-Pulse-Signature": sign_payload("whsec_test_9911", raw_body),
        "Idempotency-Key": f"idem_{payload['event_id']}",
    }

    first = await api_client.post("/v1/webhooks/ingest", content=raw_body, headers=headers)
    second = await api_client.post("/v1/webhooks/ingest", content=raw_body, headers=headers)

    assert first.status_code == 202
    assert second.status_code == 202
    assert second.headers.get("X-Idempotency-Replay") == "true"
    assert await app.state.redis.xlen("pulse:webhooks:stream") == 1
