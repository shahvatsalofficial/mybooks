RESTRICTED = {"GPL-3.0", "AGPL-3.0", "SSPL-1.0"}

def is_license_allowed(expr: str) -> bool:
    if " OR " in expr:
        branches = [b.strip("() ") for b in expr.split(" OR ")]
        return any(is_license_allowed(b) for b in branches)
    if " AND " in expr:
        parts = [p.strip("() ") for p in expr.split(" AND ")]
        return all(is_license_allowed(p) for p in parts)
    return expr.strip("() ") not in RESTRICTED
