import json
import pytest
import time_machine
from datetime import datetime, timezone
from tests.test_webhooks_api import sign_payload


@pytest.mark.asyncio
@pytest.mark.parametrize("delta_seconds,expected_status", [(299, 202), (300, 202), (301, 401), (-301, 401)])
async def test_hmac_timestamp_boundaries(api_client, delta_seconds: int, expected_status: int):
    base_time = datetime(2026, 12, 7, 12, 0, 0, tzinfo=timezone.utc)
    signed_ts = int(base_time.timestamp())
    body = json.dumps({
        "event_id": "11111111-2222-3333-4444-555555555555",
        "tenant_id": "acme_corp",
        "event_type": "invoice.paid",
        "payload": {},
    }).encode("utf-8")

    with time_machine.travel(base_time.timestamp() + delta_seconds, tick=False):
        resp = await api_client.post(
            "/v1/webhooks/ingest",
            content=body,
            headers={
                "X-Pulse-Signature": sign_payload("whsec_test_9911", body, ts=signed_ts),
                "Idempotency-Key": f"boundary_{delta_seconds}",
            },
        )
    assert resp.status_code == expected_status
