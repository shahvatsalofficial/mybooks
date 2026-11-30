def compute_line_total(cents: int, days: int, tax_bps: int = 500) -> int:
    prorated = (cents * days + 15) // 30
    tax = (prorated * tax_bps + 5000) // 10000
    return prorated + tax

CASES = [(1001, 15, 500), (3333, 7, 825), (10000, 0, 500)]
print([compute_line_total(*c) for c in CASES])
