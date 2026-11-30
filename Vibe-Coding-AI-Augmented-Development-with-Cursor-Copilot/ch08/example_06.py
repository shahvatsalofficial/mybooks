# vibeguard_gate/ast_security_scan.py (Part 3: Secret Literal Inspector)
def _check_secret_assign(node: ast.Assign) -> SecurityFinding | None:
    if not isinstance(node.value, ast.Constant) or not isinstance(node.value.value, str):
        return None
    val = node.value.value
    if len(val) < 8:
        return None
    for target in node.targets:
        if isinstance(target, ast.Name):
            low = target.id.lower()
            if any(hint in low for hint in SECRET_HINTS):
                return SecurityFinding("SEC004", node.lineno, f"Hardcoded secret in {target.id}")
    return None
