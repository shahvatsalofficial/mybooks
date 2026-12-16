from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Callable


def fetch_with_fallback(
    live_fn: Callable[[], dict],
    cache_path: Path,
) -> dict:
    try:
        fresh = live_fn()
        fresh["stale"] = False
        fresh["fetched_at"] = datetime.now(timezone.utc).isoformat()
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(json.dumps(fresh), encoding="utf-8")
        return fresh
    except (TimeoutError, ConnectionError) as exc:
        if cache_path.exists():
            cached = json.loads(cache_path.read_text(encoding="utf-8"))
            cached["stale"] = True
            cached["fallback_reason"] = str(exc)
            return cached
        raise


if __name__ == "__main__":
    cache = Path("./sandbox_cache_kb.json")
    cache.write_text(json.dumps({"sku": "MECH-KB", "price": 84.50}), encoding="utf-8")

    def offline_api() -> dict:
        raise ConnectionError("503 Service Unavailable")

    data = fetch_with_fallback(offline_api, cache)
    print(f"SKU={data['sku']} price={data['price']} stale={data['stale']}")
