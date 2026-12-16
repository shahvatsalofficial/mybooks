import csv
from pathlib import Path


def build_price_delta_report(
    previous: dict[str, float],
    current: list[dict],
    csv_out: Path,
) -> list[dict]:
    enriched: list[dict] = []
    for item in current:
        sku = item["sku"]
        now_price = float(item["current_price"])
        prev_price = previous.get(sku, now_price)
        delta = round(now_price - prev_price, 2)
        enriched.append(
            {
                "sku": sku,
                "previous_price": f"{prev_price:.2f}",
                "current_price": f"{now_price:.2f}",
                "delta": f"{delta:+.2f}",
                "deal": "YES" if now_price <= float(item["target_price"]) else "NO",
            }
        )

    csv_out.parent.mkdir(parents=True, exist_ok=True)
    with csv_out.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(
            handle,
            fieldnames=["sku", "previous_price", "current_price", "delta", "deal"],
        )
        writer.writeheader()
        writer.writerows(enriched)
    return enriched


if __name__ == "__main__":
    prev_prices = {"MECH-KB": 89.00, "USB-HUB": 39.00}
    today = [
        {"sku": "MECH-KB", "current_price": 82.50, "target_price": 85.00},
        {"sku": "USB-HUB", "current_price": 42.00, "target_price": 35.00},
    ]
    report = build_price_delta_report(prev_prices, today, Path("./pricewatch_data/daily_report.csv"))
    for row in report:
        print(row)
