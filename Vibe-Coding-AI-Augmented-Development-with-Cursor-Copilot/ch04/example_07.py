import ast

BANNED_ATTRS = {("yaml", "load"), ("os", "system")}
DEPRECATED_V1 = {"parse_obj", "dict"}

def validate_generated_ast(code: str) -> list[str]:
    tree = ast.parse(code)
    aliases = {a.asname or a.name: a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    hits = [f"Banned import: {m}" for m in aliases.values() if m in {"requests", "pickle"}]
    for n in ast.walk(tree):
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and isinstance(n.func.value, ast.Name):
            mod = aliases.get(n.func.value.id, n.func.value.id)
            if (mod, n.func.attr) in BANNED_ATTRS: hits.append(f"Banned call: {mod}.{n.func.attr}()")
            elif n.func.attr in DEPRECATED_V1: hits.append(f"Deprecated Pydantic v1 call: .{n.func.attr}()")
    return hits
