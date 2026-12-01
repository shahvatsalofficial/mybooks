def detect_monotonic_leaks(
    t0: dict[str, tuple[int, int]],
    t1: dict[str, tuple[int, int]],
    t2: dict[str, tuple[int, int]],
    min_growth_bytes: int = 10240,
) -> list[tuple[str, int, int]]:
    """Return constructors with strict growth across t0 -> t1 -> t2."""
    leaks: list[tuple[str, int, int]] = []
    for name, (c2, b2) in t2.items():
        c0, b0 = t0.get(name, (0, 0))
        c1, b1 = t1.get(name, (0, 0))
        if c0 < c1 < c2 and b0 < b1 < b2 and (b2 - b0) >= min_growth_bytes:
            leaks.append((name, c2 - c0, b2 - b0))
    return sorted(leaks, key=lambda item: item[2], reverse=True)
