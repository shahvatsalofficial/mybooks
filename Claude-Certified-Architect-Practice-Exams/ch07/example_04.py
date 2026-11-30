def weakest_domains(
    domain_pcts: dict[str, float], threshold: float = 75.0
) -> list[str]:
    flagged = [(pct, dom) for dom, pct in domain_pcts.items() if pct < threshold]
    return [dom for _, dom in sorted(flagged)]
