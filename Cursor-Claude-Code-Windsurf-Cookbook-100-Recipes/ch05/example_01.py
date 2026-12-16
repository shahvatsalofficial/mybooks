import hashlib
import hmac
import time
from fastapi import Depends, Header, HTTPException, Request, status

WEBHOOK_TOLERANCE_SECONDS = 300


def parse_signature_header(header_value: str) -> tuple[int, str]:
    parts = dict(item.split("=", 1) for item in header_value.split(",") if "=" in item)
    if "t" not in parts or "v1" not in parts:
        raise ValueError("Malformed signature header")
    return int(parts["t"]), parts["v1"]


async def verify_webhook_signature(
    request: Request,
    x_pulse_signature: str = Header(..., alias="X-Pulse-Signature"),
    secret: str = Depends(lambda: request.app.state.webhook_secret),
) -> bytes:
    raw_body = await request.body()
    try:
        timestamp, provided_sig = parse_signature_header(x_pulse_signature)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "invalid_signature", "code": "AUTH_HMAC_01"},
        ) from exc

    if abs(int(time.time()) - timestamp) > WEBHOOK_TOLERANCE_SECONDS:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "signature_expired", "code": "AUTH_HMAC_02"},
        )

    signed_payload = f"{timestamp}.".encode("utf-8") + raw_body
    expected_sig = hmac.new(
        secret.encode("utf-8"), signed_payload, hashlib.sha256
    ).hexdigest()

    if not hmac.compare_digest(expected_sig, provided_sig):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail={"error": "invalid_signature", "code": "AUTH_HMAC_01"},
        )
    return raw_body
