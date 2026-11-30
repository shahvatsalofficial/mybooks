# solution_build_ch08.py
import ast
from vibeguard_gate.ast_security_scan import SecurityFinding

def check_dynamic_imports(source: str) -> list[SecurityFinding]:
    tree = ast.parse(source)
    hits: list[SecurityFinding] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id == "__import__":
                hits.append(SecurityFinding("SEC005", node.lineno, "Dynamic __import__"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr == "import_module":
                hits.append(SecurityFinding("SEC005", node.lineno, "Dynamic import_module"))
    return hits
