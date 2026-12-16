from datetime import datetime, timezone
import html
from pathlib import Path


def render_html_digest(items: list[dict], out_path: Path) -> Path:
    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    rows_html: list[str] = []
    for item in items:
        sku = html.escape(str(item["sku"]))
        price = float(item["current_price"])
        target = float(item["target_price"])
        badge = "DEAL" if price <= target else "WATCH"
        color = "#16a34a" if badge == "DEAL" else "#64748b"
        rows_html.append(
            f"<tr><td>{sku}</td><td>${price:.2f}</td><td>${target:.2f}</td>"
            f"<td style='color:{color};font-weight:bold'>{badge}</td></tr>"
        )

    doc = (
        "<!DOCTYPE html><html><body style='font-family:sans-serif;padding:20px'>"
        f"<h2>PriceWatch Daily Digest ({stamp})</h2>"
        "<table border='1' cellpadding='8' cellspacing='0' style='border-collapse:collapse'>"
        "<tr><th>SKU</th><th>Current</th><th>Target</th><th>Status</th></tr>"
        + "".join(rows_html)
        + "</table></body></html>"
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(doc, encoding="utf-8")
    return out_path


if __name__ == "__main__":
    sample = [
        {"sku": "MECH-KB", "current_price": 79.0, "target_price": 85.0},
        {"sku": "USB-HUB", "current_price": 42.0, "target_price": 35.0},
    ]
    report = render_html_digest(sample, Path("./sandbox_digest.html"))
    print("Generated:", report.name, "size:", report.stat().st_size)
