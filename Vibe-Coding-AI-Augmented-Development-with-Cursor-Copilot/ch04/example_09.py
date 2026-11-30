import asyncio
import httpx

async def dispatch_webhook(url: str, payload: bytes, max_attempts: int = 3) -> int:
    async with httpx.AsyncClient(timeout=5.0) as client:
        for attempt in range(max_attempts):
            resp = await client.post(url, content=payload)
            if resp.status_code < 500 or attempt == max_attempts - 1:
                return resp.status_code
            await asyncio.sleep(0.5 * (2 ** attempt))
    return 503
