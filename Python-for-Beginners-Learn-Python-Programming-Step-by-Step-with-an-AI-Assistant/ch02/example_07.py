# budget_audit.py — Audited expense calculation using Decimal
from decimal import Decimal

budget = Decimal("50.00")
expenses = [
    {"item": "Cloud Lab", "cost": "12.99"},
    {"item": "Notebook", "cost": "6.50"},
    {"item": "Free Docs"},  # Missing 'cost' key intentionally
]

spent = sum(Decimal(e.get("cost", "0.00")) for e in expenses)
remaining = budget - spent
print(f"Spent: USD {spent:.2f} | Remaining: USD {remaining:.2f}")
