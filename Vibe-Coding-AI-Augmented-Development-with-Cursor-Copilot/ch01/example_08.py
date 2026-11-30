# recipe_02_ast_guard.py
import ast

def audit_python_ast(source: str) -> list[str]:
    tree = ast.parse(source)
    alerts: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, "id", "") in {"eval", "exec"}:
            alerts.append(f"L{node.lineno}: forbidden dynamic call")
        if isinstance(node, ast.ExceptHandler):
            is_broad = node.type is None or getattr(node.type, "id", "") == "Exception"
            has_raise = any(isinstance(sub, ast.Raise) for sub in ast.walk(node))
            if is_broad and not has_raise:
                alerts.append(f"L{node.lineno}: swallowed broad exception")
    return alerts
