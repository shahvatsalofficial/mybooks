# recipe_7_4_reward_hack_guard.py
import ast

def count_assertions(source: str) -> int:
    tree = ast.parse(source)
    total = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Assert):
            total += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            if node.func.attr.startswith("assert"):
                total += 1
    return total

print(count_assertions("def test_ok():\n    assert 1 == 1\n    assert 2 > 1\n"))
