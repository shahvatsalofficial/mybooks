def audit_property_drift(name: str, b_def: dict, h_def: dict) -> list[str]:
    issues: list[str] = []
    b_req = set(b_def.get("required", []))
    h_req = set(h_def.get("required", []))
    for added in sorted(h_req - b_req):
        issues.append(f"New required field on {name}: {added}")
    b_props = b_def.get("properties", {})
    h_props = h_def.get("properties", {})
    for prop, b_meta in b_props.items():
        if prop in h_props and b_meta.get("type") != h_props[prop].get("type"):
            b_t = b_meta.get("type")
            h_t = h_props[prop].get("type")
            issues.append(f"Type drift on {name}.{prop}: {b_t} -> {h_t}")
    return issues
