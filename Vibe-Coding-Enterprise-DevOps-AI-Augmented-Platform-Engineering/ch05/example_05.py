import json

def evaluate_cve_gate(findings_json: str, epss_floor: float = 0.50) -> dict[str, list[str]]:
    records = json.loads(findings_json)
    blocked: list[str] = []
    scheduled: list[str] = []
    for item in records:
        cve_id = item["cve"]
        epss = float(item.get("epss", 0.0))
        reachable = bool(item.get("reachable", False))
        if reachable and epss >= epss_floor:
            blocked.append(f"{cve_id} (EPSS={epss:.2f}, fix={item.get('fixed_version', 'none')})")
        elif reachable and epss >= 0.10:
            scheduled.append(f"{cve_id} (EPSS={epss:.2f})")
    return {"blocked": blocked, "scheduled": scheduled}
