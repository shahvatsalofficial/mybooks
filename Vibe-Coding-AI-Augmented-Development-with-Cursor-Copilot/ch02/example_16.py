# exercise_stretch_ci_gate.py
from mdc_parser import parse_mdc
from rule_validator import validate_rule
from budget_sim import simulate_rule_budget

def ci_cursor_gate(raw_rules: dict[str, str], target_file: str) -> bool:
    parsed = [parse_mdc(name, text) for name, text in raw_rules.items()]
    issues = [i for r in parsed for i in validate_rule(r)]
    return (len(issues) == 0) and bool(simulate_rule_budget(parsed, target_file, cap=1600)["within_budget"])

rules = {
    "core.mdc": "---\ndescription: Core\nalwaysApply: true\n---\nUse type hints.",
    "api.mdc": "---\ndescription: API\nglobs: [api/*.py]\nalwaysApply: false\n---\nValidate input.",
}
print("CI Gate Passed:", ci_cursor_gate(rules, "api/users.py"))
