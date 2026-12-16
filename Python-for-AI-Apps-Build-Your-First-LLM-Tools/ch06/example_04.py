from __future__ import annotations
import asyncio
import json

async def async_lookup_order(order_id: str) -> str:
    await asyncio.sleep(0.02)
    return json.dumps({"order_id": order_id, "status": "paid"})

async def async_slow_service(domain: str) -> str:
    await asyncio.sleep(5.0)  # Simulates hung upstream dependency
    return json.dumps({"domain": domain, "status": "ok"})

async def dispatch_all(calls: list[tuple[str, str]], timeout_s: float = 0.1) -> list[dict[str, str]]:
    async def run_one(name: str, arg: str) -> dict[str, str]:
        try:
            coro = async_lookup_order(arg) if name == "lookup_order" else async_slow_service(arg)
            res = await asyncio.wait_for(coro, timeout=timeout_s)
            return {"tool": name, "output": res}
        except TimeoutError:
            return {"tool": name, "output": json.dumps({"error": f"{name} timed out after {timeout_s}s"})}

    return list(await asyncio.gather(*(run_one(n, a) for n, a in calls)))

if __name__ == "__main__":
    batch = [("lookup_order", "ORD-90421"), ("slow_service", "acme.com")]
    results = asyncio.run(dispatch_all(batch, timeout_s=0.1))
    for r in results:
        print(f"{r['tool']} -> {r['output']}")
