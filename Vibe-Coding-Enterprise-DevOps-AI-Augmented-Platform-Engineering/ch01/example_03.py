def inspect_change(entry: dict, max_deletes: int) -> list[PolicyFinding]:
    findings: list[PolicyFinding] = []
    addr = entry.get("address", "unknown")
    rtype = entry.get("type", "unknown")
    change = entry.get("change", {})
    actions = change.get("actions", [])
    after = change.get("after") or {}

    if "delete" in actions and max_deletes == 0:
        findings.append(PolicyFinding(addr, "CRITICAL", "BLAST_RADIUS", "Destructive action blocked"))
    if "delete" not in actions or "create" in actions:
        tags = set((after.get("tags") or {}).keys())
        missing = sorted(REQUIRED_TAGS - tags)
        if missing:
            findings.append(PolicyFinding(addr, "HIGH", "MISSING_TAGS", f"Missing: {','.join(missing)}"))
    return findings
