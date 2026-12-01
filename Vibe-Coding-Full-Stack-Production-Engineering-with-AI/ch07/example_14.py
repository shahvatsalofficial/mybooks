def find_top_retainer_delta(
    t0: dict[str, tuple[int, int]], t2: dict[str, tuple[int, int]]
) -> tuple[str, float] | None:
    """Return the constructor with highest relative byte growth from t0 to t2."""
    best_name, best_pct = None, 0.0
    for name, (_, b0) in t0.items():
        b2 = t2.get(name, (0, 0))[1]
        if b0 >= 5000 and b2 > b0:
            pct = ((b2 - b0) / b0) * 100.0
            if pct > best_pct:
                best_name, best_pct = name, pct
    return (best_name, round(best_pct, 2)) if best_name else None
