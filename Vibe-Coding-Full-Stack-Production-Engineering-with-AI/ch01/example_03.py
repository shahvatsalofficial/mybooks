MUTATING_METHODS = {"post", "put", "patch"}

def audit_contracts(spec: dict) -> list[str]:
    errors: list[str] = []
    for path, ops in spec.get("paths", {}).items():
        for method, meta in ops.items():
            if method.lower() not in MUTATING_METHODS:
                continue
            headers = {p.get("name") for p in meta.get("parameters", []) if p.get("in") == "header"}
            if "Idempotency-Key" not in headers:
                errors.append(f"CONTRACT_ERR: {method.upper()} {path} missing Idempotency-Key header")
    for name, cfg in spec.get("services", {}).items():
        if cfg.get("depends_on") and not cfg.get("async_outbox", False):
            errors.append(f"TOPOLOGY_ERR: {name} has dependents without async_outbox=true")
    return errors
