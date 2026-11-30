# vibeguard_gate/ast_security_scan.py (Part 4: Scanner Entrypoint)
def scan_source_security(source: str) -> list[SecurityFinding]:
    tree = ast.parse(source)
    findings: list[SecurityFinding] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            hit = _check_call_node(node)
            if hit is not None:
                findings.append(hit)
        elif isinstance(node, ast.Assign):
            hit = _check_secret_assign(node)
            if hit is not None:
                findings.append(hit)
    return sorted(findings, key=lambda f: (f.line_no, f.rule_id))
