import time
from typing import Callable
import httpx


def get_with_rate_limit(
    client: httpx.Client,
    url: str,
    max_waits: int = 2,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> httpx.Response:
    for _ in range(max_waits + 1):
        resp = client.get(url, timeout=5.0)
        if resp.status_code != 429:
            resp.raise_for_status()
            return resp
        wait_sec = min(float(resp.headers.get("Retry-After", "2")), 30.0)
        print(f"Rate limited (429); sleeping {wait_sec:.1f}s")
        sleep_fn(wait_sec)
    resp.raise_for_status()
    return resp


if __name__ == "__main__":
    state = {"hits": 0}

    def throttled_api(request: httpx.Request) -> httpx.Response:
        state["hits"] += 1
        if state["hits"] == 1:
            return httpx.Response(429, headers={"Retry-After": "3"})
        return httpx.Response(200, json={"sku": "MECH-KB", "price": 82.5})

    with httpx.Client(transport=httpx.MockTransport(throttled_api)) as client:
        r = get_with_rate_limit(client, "https://api.example.com/kb", sleep_fn=lambda _: None)
        print("Recovered:", r.json())
