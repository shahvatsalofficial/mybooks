# verify_recipe_04.py
from recipe_04_diff_scope_guard import check_diff_scope

patch = {"billing/client.py": 42, "billing/legacy.py": -18, "tests/test_client.py": 75}
allowed = {"billing/client.py", "tests/test_client.py"}
print("Scope violations:", check_diff_scope(patch, allowed, max_lines=120))
