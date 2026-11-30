# vibeguard_gate/ast_security_scan.py (Part 2: Call Sink Inspector)
def _check_call_node(node: ast.Call) -> SecurityFinding | None:
    if isinstance(node.func, ast.Name) and node.func.id in DANGEROUS_CALLS:
        return SecurityFinding("SEC001", node.lineno, f"Unsafe {node.func.id}()")
    if isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name):
        pair = (node.func.value.id, node.func.attr)
        if pair in DANGEROUS_ATTRS:
            return SecurityFinding("SEC002", node.lineno, f"Unsafe {pair[0]}.{pair[1]}")
    for kw in node.keywords:
        if kw.arg == "shell" and isinstance(kw.value, ast.Constant) and kw.value.value is True:
            return SecurityFinding("SEC003", node.lineno, "subprocess shell=True")
    return None
