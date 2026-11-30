# vibe_quickwin/diff_guard.py
import ast

FORBIDDEN = {"eval", "exec", "compile"}

def scan_source(source: str) -> list[str]:
    alerts: list[str] = []
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") in FORBIDDEN:
            alerts.append(f"L{node.lineno}: forbidden call {node.func.id}")
        elif isinstance(node, ast.ExceptHandler) and node.type is None:
            alerts.append(f"L{node.lineno}: bare except clause")
        elif isinstance(node, ast.FunctionDef) and node.returns is None:
            alerts.append(f"L{node.lineno}: missing return type on {node.name}")
    return alerts
