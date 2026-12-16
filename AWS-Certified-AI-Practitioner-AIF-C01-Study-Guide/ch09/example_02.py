weights = {"D1": (24, 0.20), "D2": (29, 0.24), "D3": (34, 0.28), "D4": (17, 0.14), "D5": (16, 0.14)}
total = sum(c for c, _ in weights.values())
for d, (c, w) in weights.items():
    print(f"{d}: {c} questions ({c/total*100:.1f}% vs {w*100:.0f}% blueprint)")
