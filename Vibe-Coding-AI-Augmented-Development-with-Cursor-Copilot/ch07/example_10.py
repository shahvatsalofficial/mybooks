# vibeguard_debug/self_heal.py (Part 2: Suppression Detector)
def has_broad_suppression(source: str) -> bool:
    tree = ast.parse(source)
    for node in ast.walk(tree):
        if not isinstance(node, ast.ExceptHandler):
            continue
        if node.type is None:
            return True
        if isinstance(node.type, ast.Name) and node.type.id == "Exception":
            if _is_trivial_body(node.body):
                return True
    return False
