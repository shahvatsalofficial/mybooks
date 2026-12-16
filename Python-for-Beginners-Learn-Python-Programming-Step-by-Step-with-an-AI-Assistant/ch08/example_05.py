# proj05_expense_splitter.py — Split shared expenses from JSON data
import json
from decimal import Decimal


def split_bill(json_payload: str, people: int) -> dict:
    """Compute total spend and per-person share from a JSON item list."""
    if people <= 0:
        raise ValueError("Number of people must be positive.")
    items = json.loads(json_payload)
    total = sum(Decimal(str(item["cost"])) for item in items)
    per_person = (total / people).quantize(Decimal("0.01"))
    return {"total": total, "per_person": per_person}


payload = '[{"item": "Pizza", "cost": 24.50}, {"item": "Drinks", "cost": 9.50}]'
res = split_bill(payload, people=3)
print(f"Total: USD {res['total']} | Each pays: USD {res['per_person']}")
