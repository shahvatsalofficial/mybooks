import asyncio
import random
import time
import httpx


class CircuitOpenError(RuntimeError):
    pass


class ResilientWebhookClient:
    def __init__(self, failure_threshold: int = 5, reset_timeout: float = 30.0) -> None:
        self.failure_threshold = failure_threshold
        self.reset_timeout = reset_timeout
        self.failures = 0
        self.opened_at: float | None = None
        self.client = httpx.AsyncClient(timeout=httpx.Timeout(3.0, connect=1.0))

    def _check_circuit(self) -> None:
        if self.opened_at is not None:
            if (time.monotonic() - self.opened_at) < self.reset_timeout:
                raise CircuitOpenError("Circuit breaker is OPEN")
            self.opened_at = None  # Half-open probe allowed

    async def post_with_retry(self, url: str, json_body: dict, max_attempts: int = 3) -> httpx.Response:
        self._check_circuit()
        for attempt in range(1, max_attempts + 1):
            try:
                resp = await self.client.post(url, json=json_body)
                if resp.status_code < 500 and resp.status_code != 429:
                    self.failures = 0
                    return resp
                raise httpx.HTTPStatusError("Upstream error", request=resp.request, response=resp)
            except (httpx.TimeoutException, httpx.HTTPStatusError) as exc:
                self.failures += 1
                if self.failures >= self.failure_threshold:
                    self.opened_at = time.monotonic()
                    raise CircuitOpenError("Circuit tripped to OPEN") from exc
                if attempt == max_attempts:
                    raise
                delay = (0.2 * (2 ** (attempt - 1))) + random.uniform(0.0, 0.1)
                await asyncio.sleep(delay)
        raise RuntimeError("Unreachable")
