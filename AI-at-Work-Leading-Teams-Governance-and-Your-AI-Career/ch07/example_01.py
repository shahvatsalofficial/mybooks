staff = [
    {"name": "Alex (Ops)", "data_safety": 4, "prompt_design": 4, "verification": 2, "automation": 2},
    {"name": "Sam (FP&A)", "data_safety": 5, "prompt_design": 3, "verification": 5, "automation": 4},
    {"name": "Priya (Exec)", "data_safety": 5, "prompt_design": 3, "verification": 4, "automation": 1},
]
for s in staff:
    skills = {k: v for k, v in s.items() if k != "name"}
    weakest = min(skills, key=skills.get)
    avg = round(sum(skills.values()) / len(skills), 2)
    tier = "Tier 2 Builder" if avg >= 3.5 else "Tier 1 Practitioner"
    print(f"{s['name']:13} | Avg={avg:4.2f} | Track={tier:19} | Focus={weakest}")
