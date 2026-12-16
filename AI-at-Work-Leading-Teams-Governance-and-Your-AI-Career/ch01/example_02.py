departments = [
    {"dept": "Operations", "staff": 95, "weekly_users": 18, "shadow_users": 19, "confidence_avg": 2.4},
    {"dept": "Sales", "staff": 55, "weekly_users": 24, "shadow_users": 14, "confidence_avg": 3.6},
    {"dept": "Finance", "staff": 35, "weekly_users": 6, "shadow_users": 3, "confidence_avg": 2.1},
    {"dept": "People_IT", "staff": 55, "weekly_users": 19, "shadow_users": 5, "confidence_avg": 3.3},
]
for d in departments:
    adoption_pct = round((d["weekly_users"] / d["staff"]) * 100, 1)
    shadow_pct = round((d["shadow_users"] / d["staff"]) * 100, 1)
    action = "URGENT_GOVERNANCE" if shadow_pct > 20 else "CHAMPION_COACHING"
    print(f"{d['dept']:10} | Approved={adoption_pct:5}% | Shadow={shadow_pct:5}% | {action}")
