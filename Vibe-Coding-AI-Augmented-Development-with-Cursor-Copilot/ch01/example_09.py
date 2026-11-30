# verify_recipe_02.py
from recipe_02_ast_guard import audit_python_ast

unsafe_code = """
def process_event(payload: dict) -> bool:
    try:
        return bool(eval(payload["expr"]))
    except Exception:
        return False
"""
for alert in audit_python_ast(unsafe_code):
    print(alert)
