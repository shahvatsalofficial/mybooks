# format_report.py — Clean tabular alignment with f-strings
items = [
    {"name": "Python Setup", "mins": 25, "cost": 0.0},
    {"name": "Cloud Sandbox", "mins": 45, "cost": 4.5},
]

for entry in items:
    print(f"{entry['name']:<16} | {entry['mins']:>3} min | USD {entry['cost']:>5.2f}")
