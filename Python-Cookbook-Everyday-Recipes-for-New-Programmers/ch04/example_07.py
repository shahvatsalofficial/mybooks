import logging
from pathlib import Path
import sys
import httpx


def process_watchlist(
    client: httpx.Client,
    items: list[dict],
    cache_dir: Path,
    logger: logging.Logger,
) -> dict[str, int]:
    summary = {"ok": 0, "stale": 0, "failed": 0}
    for item in items:
        sku = item["sku"]
        cache_file = cache_dir / f"{sku}.json"
        try:
            data = fetch_with_fallback(
                lambda u=item["url"]: retry_with_backoff(
                    lambda: _get_json_price(client, u),
                    retry_on=(httpx.TimeoutException, httpx.TransportError),
                    max_attempts=3,
                    base_delay=0.1,
                    sleep_fn=lambda _: None,
                ),
                cache_file,
            )
            key = "stale" if data.get("stale") else "ok"
            summary[key] += 1
            logger.info(f"Processed {sku}: ${data['price']} ({key})")
        except Exception as exc:
            summary["failed"] += 1
            logger.error(f"Failed {sku}: {exc}")
    return summary


def _get_json_price(client: httpx.Client, url: str) -> dict:
    resp = client.get(url, timeout=3.0)
    if resp.status_code >= 500:
        raise ConnectionError(f"Server {resp.status_code}")
    resp.raise_for_status()
    return resp.json()


if __name__ == "__main__":
    logging.basicConfig(stream=sys.stdout, level=logging.INFO, format="%(levelname)s %(message)s")
    log = logging.getLogger("pw")
    cdir = Path("./pricewatch_data/cache")
    cdir.mkdir(parents=True, exist_ok=True)
    (cdir / "USB-HUB.json").write_text('{"sku":"USB-HUB","price":29.99}', encoding="utf-8")

    def fake_net(req: httpx.Request) -> httpx.Response:
        if "kb" in str(req.url):
            return httpx.Response(200, json={"sku": "MECH-KB", "price": 82.50})
        return httpx.Response(503, text="down")

    wl = [
        {"sku": "MECH-KB", "url": "https://api.example.com/kb"},
        {"sku": "USB-HUB", "url": "https://api.example.com/hub"},
    ]
    with httpx.Client(transport=httpx.MockTransport(fake_net)) as client:
        print("Summary:", process_watchlist(client, wl, cdir, log))
