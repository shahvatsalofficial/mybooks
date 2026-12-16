import asyncio
import json
from fastapi import APIRouter, Request
from fastapi.responses import StreamingResponse

router = APIRouter(prefix="/v1/streams", tags=["streams"])


@router.get("/jobs/{job_id}")
async def stream_job_events(job_id: str, request: Request) -> StreamingResponse:
    redis = request.app.state.redis
    pubsub = redis.pubsub()
    channel = f"pulse:job:{job_id}"
    await pubsub.subscribe(channel)

    async def event_generator():
        try:
            while True:
                if await request.is_disconnected():
                    break
                msg = await pubsub.get_message(ignore_subscribe_messages=True, timeout=15.0)
                if msg is None:
                    yield ": keep-alive\n\n"
                    continue
                data = msg["data"].decode("utf-8") if isinstance(msg["data"], bytes) else msg["data"]
                yield f"event: job_update\ndata: {json.dumps({'job_id': job_id, 'status': data})}\n\n"
                if data in ("COMPLETED", "FAILED"):
                    break
                await asyncio.sleep(0.05)
        finally:
            await pubsub.unsubscribe(channel)
            await pubsub.close()

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
