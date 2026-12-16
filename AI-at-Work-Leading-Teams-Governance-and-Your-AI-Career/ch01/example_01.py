tasks = [
    {"name": "Weekly vendor variance summary", "mins_per_wk": 180, "risk": 2, "text_heavy": 5},
    {"name": "Cold-chain incident root-cause draft", "mins_per_wk": 120, "risk": 3, "text_heavy": 4},
    {"name": "Payroll tax filing reconciliation", "mins_per_wk": 240, "risk": 5, "text_heavy": 2},
]
for t in tasks:
    score = round((t["mins_per_wk"] / 60) * t["text_heavy"] / t["risk"], 2)
    print(f"{t['name']}: Priority={score} ({'PILOT' if score >= 4.0 else 'DEFER'})")
