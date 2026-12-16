import uuid
from redis.asyncio import Redis

ACQUIRE_FENCED_LUA = """
if redis.call("EXISTS", KEYS[1]) == 0 then
  local token = redis.call("INCR", KEYS[2])
  redis.call("SET", KEYS[1], ARGV[1] .. ":" .. token, "PX", ARGV[2])
  return token
end
return 0
"""

RELEASE_FENCED_LUA = """
if redis.call("GET", KEYS[1]) == ARGV[1] then
  return redis.call("DEL", KEYS[1])
end
return 0
"""


class FencedRedisLock:
    def __init__(self, redis: Redis, resource: str, ttl_ms: int = 10000) -> None:
        self.redis = redis
        self.lock_key = f"lock:{resource}"
        self.fence_key = f"fence:{resource}"
        self.ttl_ms = ttl_ms
        self.owner_id = str(uuid.uuid4())
        self.token: int | None = None

    async def acquire(self) -> int | None:
        token = await self.redis.eval(
            ACQUIRE_FENCED_LUA, 2, self.lock_key, self.fence_key, self.owner_id, self.ttl_ms
        )
        if int(token) == 0:
            return None
        self.token = int(token)
        return self.token

    async def release(self) -> bool:
        if self.token is None:
            return False
        expected = f"{self.owner_id}:{self.token}"
        deleted = await self.redis.eval(RELEASE_FENCED_LUA, 1, self.lock_key, expected)
        self.token = None
        return int(deleted) == 1
