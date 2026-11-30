# verify_recipe_03.py
from recipe_03_context_budget import check_context_budget

sample_buckets = {
    "rules": "Always use Python 3.12 type hints.",
    "spec": "Implement idempotent webhook handler.",
    "code": "def handle(event_id: str) -> bool:\n    return True\n",
    "errors": "",
    "history": "turn " * 6000,
}
print(check_context_budget(sample_buckets, total_cap=32000))
