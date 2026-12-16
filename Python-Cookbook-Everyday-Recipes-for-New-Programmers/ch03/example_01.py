import csv
from pathlib import Path


def clean_price_csv(src: Path, dst: Path) -> dict[str, int]:
    """Deduplicate by SKU (keeping lowest price) and normalize currency strings."""
    best_by_sku: dict[str, dict[str, str | float]] = {}
    stats = {"rows_read": 0, "skipped": 0, "written": 0}

    with src.open("r", encoding="utf-8-sig", newline="") as infile:
        reader = csv.DictReader(infile)
        for row in reader:
            stats["rows_read"] += 1
            sku = (row.get("sku") or "").strip().upper()
            raw_price = (row.get("price") or "").replace("$", "").replace(",", "").strip()
            if not sku or not raw_price:
                stats["skipped"] += 1
                continue
            try:
                price = round(float(raw_price), 2)
            except ValueError:
                stats["skipped"] += 1
                continue

            existing = best_by_sku.get(sku)
            if existing is None or price < float(existing["price"]):
                best_by_sku[sku] = {
                    "sku": sku,
                    "title": (row.get("title") or "Unknown").strip(),
                    "price": f"{price:.2f}",
                }

    with dst.open("w", encoding="utf-8", newline="") as outfile:
        writer = csv.DictWriter(outfile, fieldnames=["sku", "title", "price"])
        writer.writeheader()
        for record in sorted(best_by_sku.values(), key=lambda r: str(r["sku"])):
            writer.writerow(record)
            stats["written"] += 1
    return stats


if __name__ == "__main__":
    raw = Path("./sandbox_dirty.csv")
    raw.write_text(
        '\ufeffsku,title,price\n'
        'mech-kb,"Keyboard, Compact","$1,099.00"\n'
        'MECH-KB,"Keyboard, Compact","$84.50"\n'
        'bad-row,Broken,N/A\n',
        encoding="utf-8",
    )
    cleaned = Path("./sandbox_clean.csv")
    print("Stats:", clean_price_csv(raw, cleaned))
    print(cleaned.read_text(encoding="utf-8").strip())
