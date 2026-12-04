def scan_python_secrets(source: str, min_entropy: float = 3.8) -> list[str]:
    alerts: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Assign) or not isinstance(node.value, ast.Constant):
            continue
        val = node.value.value
        if not isinstance(val, str) or len(val) < 16:
            continue
        names = [t.id.lower() for t in node.targets if isinstance(t, ast.Name)]
        ent = shannon_entropy(val)
        if any(k in n for n in names for k in SENSITIVE_NAMES) or ent >= min_entropy:
            alerts.append(f"Line {node.lineno}: potential secret (entropy={ent:.2f})")
    return alerts
