import asyncio
import pytest


@pytest.mark.asyncio
async def test_fenced_lock_under_simultaneous_barrier(redis_client):
    barrier = asyncio.Barrier(20)
    from app.locks.fenced_lock import FencedRedisLock

    async def contend():
        lock = FencedRedisLock(redis_client, "payout_batch_99", ttl_ms=5000)
        await barrier.wait()
        return await lock.acquire()

    results = await asyncio.gather(*(contend() for _ in range(20)))
    winners = [token for token in results if token is not None]
    assert len(winners) == 1, f"Expected exactly 1 lock winner, got {winners}"
