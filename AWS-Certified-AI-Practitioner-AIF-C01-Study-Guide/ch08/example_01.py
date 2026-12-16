scores = {"D1": (15, 17), "D2": (18, 21), "D3": (20, 24), "D4": (10, 12), "D5": (10, 11)}
total_right = sum(r for r, _ in scores.values())
total_q = sum(t for _, t in scores.values())
for dom, (r, t) in scores.items():
    print(f"{dom}: {r}/{t} ({r/t*100:.1f}%)")
print(f"Overall: {total_right}/{total_q} ({total_right/total_q*100:.1f}%)")
