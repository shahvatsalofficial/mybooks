import ast

BANNED_IMPORTS = {"requests", "pickle", "telnetlib"}
BANNED_CALLS = {"eval", "exec", "print"}

def check_negative_constraints(code: str) -> list[str]:
    violations: list[str] = []
    for node in ast.walk(ast.parse(code)):
        if isinstance(node, ast.Import):
            violations.extend(f"Banned import: {a.name}" for a in node.names if a.name in BANNED_IMPORTS)
        elif isinstance(node, ast.ImportFrom) and node.module in BANNED_IMPORTS:
            violations.append(f"Banned import: {node.module}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in BANNED_CALLS:
            violations.append(f"Banned call: {node.func.id}() at line {node.lineno}")
    return violations
