# exercise_build_length_guard.py
import ast

def check_function_lengths(source: str, max_lines: int = 15) -> list[str]:
    tree = ast.parse(source)
    alerts: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef) and not node.name.startswith("_"):
            span = (node.end_lineno or node.lineno) - node.lineno + 1
            if span > max_lines:
                alerts.append(f"L{node.lineno}: {node.name} is {span} lines (max {max_lines})")
    return alerts

sample = "def big_fn():\n" + "    x = 1\n" * 16 + "    return x\n"
print(check_function_lengths(sample, max_lines=15))
