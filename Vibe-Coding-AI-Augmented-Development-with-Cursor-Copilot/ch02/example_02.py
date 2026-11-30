# cursor_rule_audit/rule_validator.py
from mdc_parser import MdcRule

def validate_rule(rule: MdcRule, max_rule_tokens: int = 600) -> list[str]:
    issues: list[str] = []
    if rule.body_tokens > max_rule_tokens:
        issues.append(f"{rule.name}: {rule.body_tokens} tokens exceeds cap {max_rule_tokens}")
    if rule.always_apply and rule.globs:
        issues.append(f"{rule.name}: alwaysApply=true should not define globs")
    if not rule.always_apply and not rule.globs and not rule.description:
        issues.append(f"{rule.name}: agent/manual rule needs a non-empty description")
    if any(g in {"*", "**", "**/*"} for g in rule.globs):
        issues.append(f"{rule.name}: overly broad glob behaves like alwaysApply")
    return issues
