gl_rows = [
    {"acct": "Cold-Chain Fuel", "budget": 142000, "actual": 161500, "note": "Diesel surcharge +14%"},
    {"acct": "Warehouse Overtime", "budget": 48000, "actual": 62400, "note": "Denver hub storm backlog"},
    {"acct": "Office Supplies", "budget": 6500, "actual": 7100, "note": "Minor restock"},
]
payload = []
for r in gl_rows:
    delta = r["actual"] - r["budget"]
    pct = round((delta / r["budget"]) * 100, 1)
    if abs(delta) >= 10000:
        payload.append(f"{r['acct']}: Actual={r['actual']} vs Budget={r['budget']} (Delta=+{delta}, +{pct}%) | {r['note']}")
print("\n".join(payload))
