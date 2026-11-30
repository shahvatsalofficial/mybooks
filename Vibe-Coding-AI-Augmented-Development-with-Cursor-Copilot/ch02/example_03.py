# cursor_rule_audit/budget_sim.py
from fnmatch import fnmatch
from mdc_parser import MdcRule

def simulate_rule_budget(rules: list[MdcRule], target_path: str, cap: int = 1600) -> dict[str, object]:
    active = [r for r in rules if r.always_apply or any(fnmatch(target_path, g) for g in r.globs)]
    total_tokens = sum(r.body_tokens for r in active)
    return {
        "target": target_path, "active_rules": [r.name for r in active],
        "total_tokens": total_tokens, "within_budget": total_tokens <= cap,
    }
