import time
import logging
from fastapi import HTTPException, Request, Response
from redis.asyncio import Redis

logger = logging.getLogger("pulse.ratelimit")

TOKEN_BUCKET_LUA = """
local key = KEYS[1]
local capacity = tonumber(ARGV[1])
local refill_rate = tonumber(ARGV[2])
local now = tonumber(ARGV[3])
local requested = tonumber(ARGV[4])

local data = redis.call("HMGET", key, "tokens", "last_refill")
local tokens = tonumber(data[1])
local last_refill = tonumber(data[2])

if tokens == nil then
  tokens = capacity
  last_refill = now
else
  local elapsed = math.max(0, now - last_refill)
  tokens = math.min(capacity, tokens + (elapsed * refill_rate))
  last_refill = now
end

if tokens < requested then
  local wait_sec = math.ceil((requested - tokens) / refill_rate)
  redis.call("HMSET", key, "tokens", tokens, "last_refill", last_refill)
  redis.call("EXPIRE", key, math.ceil(capacity / refill_rate) + 10)
  return {0, math.floor(tokens), wait_sec}
end

tokens = tokens - requested
redis.call("HMSET", key, "tokens", tokens, "last_refill", last_refill)
redis.call("EXPIRE", key, math.ceil(capacity / refill_rate) + 10)
return {1, math.floor(tokens), 0}
"""


async def enforce_rate_limit(
    redis: Redis, tenant_id: str, response: Response, capacity: int = 100, refill_rate: float = 10.0
) -> None:
    try:
        allowed, remaining, retry_after = await redis.eval(
            TOKEN_BUCKET_LUA, 1, f"rl:tenant:{tenant_id}", capacity, refill_rate, time.time(), 1
        )
    except Exception as exc:
        logger.warning("rate_limiter_fail_open tenant=%s err=%s", tenant_id, exc)
        return

    response.headers["X-RateLimit-Limit"] = str(capacity)
    response.headers["X-RateLimit-Remaining"] = str(remaining)
    if int(allowed) == 0:
        raise HTTPException(
            status_code=429,
            detail={"error": "rate_limit_exceeded"},
            headers={"Retry-After": str(retry_after)},
        )
