def check_encryption(entry: dict) -> list[PolicyFinding]:
    rtype = entry.get("type", "")
    if rtype not in ENCRYPTED_TYPES:
        return []
    after = entry.get("change", {}).get("after") or {}
    has_kms = bool(after.get("kms_key_id") or after.get("kms_master_key_id"))
    if after.get("storage_encrypted") is True or has_kms:
        return []
    addr = entry.get("address", "unknown")
    return [PolicyFinding(addr, "CRITICAL", "KMS_REQUIRED", f"{rtype} lacks encryption")]


def evaluate_plan(plan_path: Path, max_deletes: int = 0) -> int:
    payload = json.loads(plan_path.read_text(encoding="utf-8"))
    changes = payload.get("resource_changes", [])
    findings: list[PolicyFinding] = []
    for item in changes:
        findings.extend(inspect_change(item, max_deletes))
        if "delete" not in item.get("change", {}).get("actions", []) or "create" in item.get("change", {}).get("actions", []):
            findings.extend(check_encryption(item))
    for f in findings:
        print(f"[{f.severity}] {f.rule} :: {f.address} -> {f.detail}")
    print(f"SUMMARY: checked={len(changes)} violations={len(findings)}")
    return 1 if findings else 0
