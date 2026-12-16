import json
from uuid import UUID
from fastapi import APIRouter, Depends, Request, status
from pydantic import BaseModel, Field

router = APIRouter(prefix="/v1/webhooks", tags=["webhooks"])


class WebhookEnvelope(BaseModel):
    event_id: UUID
    tenant_id: str = Field(min_length=3, max_length=64)
    event_type: str = Field(pattern=r"^[a-z]+\.[a-z_]+$")
    payload: dict


@router.post("/ingest", status_code=status.HTTP_202_ACCEPTED)
async def ingest_webhook(
    envelope: WebhookEnvelope,
    request: Request,
) -> dict[str, str | bool]:
    redis = request.app.state.redis
    stream_id = await redis.xadd(
        "pulse:webhooks:stream",
        {
            "event_id": str(envelope.event_id),
            "tenant_id": envelope.tenant_id,
            "event_type": envelope.event_type,
            "payload": json.dumps(envelope.payload),
        },
        maxlen=100_000,
        approximate=True,
    )
    return {
        "accepted": True,
        "event_id": str(envelope.event_id),
        "stream_id": stream_id.decode("utf-8") if isinstance(stream_id, bytes) else stream_id,
    }
