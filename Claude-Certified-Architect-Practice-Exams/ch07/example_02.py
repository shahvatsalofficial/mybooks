BLUEPRINT = {
    "D1": (0.27, 22), "D2": (0.20, 16), "D3": (0.20, 16),
    "D4": (0.18, 14), "D5": (0.15, 12),
}


def score_exam(correct_by_domain: dict[str, int]) -> tuple[float, dict[str, float]]:
    domain_pcts: dict[str, float] = {}
    weighted_sum = 0.0
    for dom, (weight, total) in BLUEPRINT.items():
        pct = correct_by_domain.get(dom, 0) / total
        domain_pcts[dom] = round(pct * 100, 1)
        weighted_sum += pct * weight
    return round(weighted_sum * 1000, 1), domain_pcts
