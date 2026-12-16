pillars = [
    {"pillar": "Domain Workflows Shipped", "q1": 1, "q2": 2, "q3": 3, "target": 3},
    {"pillar": "Governance / AUP Artifacts", "q1": 0, "q2": 1, "q3": 2, "target": 2},
    {"pillar": "Verified ROI Case Studies", "q1": 0, "q2": 1, "q3": 3, "target": 3},
    {"pillar": "Internal / External Demos", "q1": 1, "q2": 2, "q3": 4, "target": 4},
]
for p in pillars:
    pct = min(100, round((p["q3"] / p["target"]) * 100))
    status = "PROMOTION_READY" if pct == 100 else "IN_PROGRESS"
    print(f"{p['pillar']:27} | Progress={p['q3']}/{p['target']} ({pct:3}%) | {status}")
