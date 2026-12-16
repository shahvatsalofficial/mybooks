import json
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from redis.asyncio import Redis


class WebhookIdempotencyMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, redis_client: Redis) -> None:
        super().__init__(app)
        self.redis = redis_client

    async def dispatch(self, request: Request, call_next) -> Response:
        if request.method != "POST" or not request.url.path.startswith("/v1/webhooks"):
            return await call_next(request)

        idem_key = request.headers.get("Idempotency-Key")
        if not idem_key:
            return Response(
                content=json.dumps({"error": "missing_idempotency_key"}),
                status_code=400,
                media_type="application/json",
            )

        cache_key = f"idem:wh:{idem_key}"
        acquired = await self.redis.set(cache_key, "PROCESSING", nx=True, ex=60)
        if not acquired:
            existing = await self.redis.get(cache_key)
            if existing == b"PROCESSING" or existing is None:
                return Response(
                    content=json.dumps({"error": "request_in_flight"}),
                    status_code=409,
                    headers={"Retry-After": "2"},
                    media_type="application/json",
                )
            payload = json.loads(existing.decode("utf-8"))
            return Response(
                content=payload["body"],
                status_code=payload["status"],
                headers={"X-Idempotency-Replay": "true"},
                media_type="application/json",
            )

        response = await call_next(request)
        body = b"".join([chunk async for chunk in response.body_iterator])
        if 200 <= response.status_code < 500:
            await self.redis.set(cache_key, json.dumps({"status": response.status_code, "body": body.decode("utf-8")}), ex=86400)
        else:
            await self.redis.delete(cache_key)
        return Response(content=body, status_code=response.status_code, headers=dict(response.headers), media_type=response.media_type)
