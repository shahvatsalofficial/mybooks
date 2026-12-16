scores = {"D1": (15, 17), "D2": (16, 21), "D3": (17, 24), "D4": (10, 12), "D5": (10, 11)}
for dom, (r, t) in sorted(scores.items(), key=lambda x: x[1][0]/x[1][1]):
    pct = r / t * 100
    status = "REMEDIATE" if pct < 75 else "PASS"
    print(f"{dom}: {pct:.1f}% [{status}]")
