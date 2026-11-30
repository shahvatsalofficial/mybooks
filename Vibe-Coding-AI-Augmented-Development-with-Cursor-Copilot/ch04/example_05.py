import ast

BANNED_ATTRS = {("yaml", "load"), ("os", "system")}

def check_banned_attributes(code: str) -> list[str]:
    tree = ast.parse(code)
    hits: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            owner = node.func.value
            if isinstance(owner, ast.Name) and (owner.id, node.func.attr) in BANNED_ATTRS:
                hits.append(f"Banned attribute call: {owner.id}.{node.func.attr}()")
    return hits
