# recipe_8_2_tls_verify_guard.py
import ast

def find_tls_bypasses(source: str) -> list[int]:
    lines: list[int] = []
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.Call):
            continue
        for kw in node.keywords:
            if kw.arg == "verify" and isinstance(kw.value, ast.Constant):
                if kw.value.value is False:
                    lines.append(node.lineno)
    return sorted(lines)

print(find_tls_bypasses("requests.get('https://api.example.com', verify=False)"))
