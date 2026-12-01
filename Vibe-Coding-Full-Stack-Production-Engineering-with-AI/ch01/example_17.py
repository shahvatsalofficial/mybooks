import ast
from pathlib import Path

def check_module_imports(src_root: Path, allowed_public: str = "api") -> list[str]:
    violations: list[str] = []
    for py_file in sorted(src_root.rglob("*.py")):
        rel = py_file.relative_to(src_root)
        owner = rel.parts[0]
        tree = ast.parse(py_file.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module:
                target = node.module.split(".")[0]
                if target != owner and f".{allowed_public}" not in node.module:
                    violations.append(f"BOUNDARY_ERR: {rel} imports private '{node.module}'")
    return violations
