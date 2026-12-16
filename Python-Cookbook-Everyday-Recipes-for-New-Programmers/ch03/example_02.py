import json
from typing import Any


def flatten_catalog(payload: dict[str, Any]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    store_name = payload.get("store", {}).get("name", "unknown")

    for product in payload.get("items", []):
        pricing = product.get("pricing") or {}
        inventory = product.get("inventory") or {}
        rows.append(
            {
                "store": store_name,
                "sku": product.get("sku", ""),
                "currency": pricing.get("currency", "USD"),
                "amount": float(pricing.get("amount", 0.0)),
                "in_stock": bool(inventory.get("available", False)),
                "qty": int(inventory.get("qty", 0)),
            }
        )
    return rows


if __name__ == "__main__":
    raw_json = json.dumps(
        {
            "store": {"name": "TechDepot"},
            "items": [
                {"sku": "USB-HUB", "pricing": {"currency": "USD", "amount": 29.99}, "inventory": {"available": True, "qty": 14}},
                {"sku": "HDMI-CBL", "pricing": {"amount": 11.50}},
            ],
        }
    )
    parsed = json.loads(raw_json)
    for row in flatten_catalog(parsed):
        print(row)
