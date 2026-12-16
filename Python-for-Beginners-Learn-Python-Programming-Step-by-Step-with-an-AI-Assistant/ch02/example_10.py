# expense_entry.py
expense = {
    "item": "Python Notebook",
    "category": "Study",
    "amount": 6.5,
    "essential": True,
}

flag = "Essential" if expense["essential"] else "Optional"
print(f"{expense['item']} ({expense['category']}) - USD {expense['amount']:.2f} [{flag}]")
