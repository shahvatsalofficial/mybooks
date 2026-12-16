# test_pricewatch_pipeline.py
from pathlib import Path
import csv
import httpx


def run_pricewatch_step(
    client: httpx.Client,
    watchlist: list[dict],
    out_csv: Path,
) -> int:
    rows: list[dict[str, str]] = []
    for item in watchlist:
        resp = client.get(item["url"])
        resp.raise_for_status()
        price = float(resp.json()["price"])
        rows.append(
            {
                "sku": item["sku"],
                "price": f"{price:.2f}",
                "deal": "YES" if price <= item["target"] else "NO",
            }
        )

    with out_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["sku", "price", "deal"])
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def test_pricewatch_end_to_end_offline(tmp_path: Path) -> None:
    def fake_server(request: httpx.Request) -> httpx.Response:
        prices = {"/kb": 80.0, "/hub": 45.0}
        return httpx.Response(200, json={"price": prices[request.url.path]})

    client = httpx.Client(transport=httpx.MockTransport(fake_server))
    wl = [
        {"sku": "MECH-KB", "target": 85.0, "url": "https://api.example.com/kb"},
        {"sku": "USB-HUB", "target": 35.0, "url": "https://api.example.com/hub"},
    ]
    out_csv = tmp_path / "daily.csv"

    written = run_pricewatch_step(client, wl, out_csv)

    assert written == 2
    saved = list(csv.DictReader(out_csv.open("r", encoding="utf-8")))
    assert saved == [
        {"sku": "MECH-KB", "price": "80.00", "deal": "YES"},
        {"sku": "USB-HUB", "price": "45.00", "deal": "NO"},
    ]
