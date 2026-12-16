cohorts = [
    {"track": "Influencer_Prompt_Course", "enrolled": 45, "shipped_workflow": 4, "cost": 67500},
    {"track": "Internal_Champion_Clinic", "enrolled": 60, "shipped_workflow": 42, "cost": 8500},
]
for c in cohorts:
    conv = round((c["shipped_workflow"] / c["enrolled"]) * 100, 1)
    cost_per_win = round(c["cost"] / c["shipped_workflow"], 0)
    print(f"{c['track']:25} | Conversion={conv:4.1f}% | Cost/Workflow=USD {cost_per_win:6.0f}")
