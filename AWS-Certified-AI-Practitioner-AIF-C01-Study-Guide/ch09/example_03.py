missed = [44, 60, 76, 115]
ranges = [("D1", 1, 24), ("D2", 25, 53), ("D3", 54, 87), ("D4", 88, 104), ("D5", 105, 120)]
for q in missed:
    dom = next(d for d, lo, hi in ranges if lo <= q <= hi)
    print(f"Q{q} -> {dom}")
