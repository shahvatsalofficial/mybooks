def _audit_statement(idx: int, stmt: dict[str, object]) -> list[str]:
    issues: list[str] = []
    for act in _as_list(stmt.get("Action")):
        if act == "*" or act.endswith(":*"):
            issues.append(f"Stmt {idx}: wildcard action '{act}' forbidden")
        if act in ESCALATION_ACTIONS and "Condition" not in stmt:
            issues.append(f"Stmt {idx}: '{act}' requires Condition block")
    if "*" in _as_list(stmt.get("Resource")):
        issues.append(f"Stmt {idx}: bare wildcard Resource '*' forbidden")
    return issues
