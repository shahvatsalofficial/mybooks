# cursor_rule_audit/run_audit.py
from mdc_parser import parse_mdc
from rule_validator import validate_rule
from budget_sim import simulate_rule_budget

r1 = parse_mdc("00-core.mdc", "---\ndescription: Core\nalwaysApply: true\n---\nUse Python 3.12.")
r2 = parse_mdc("10-api.mdc", "---\ndescription: API\nglobs: [src/api/*.py]\nalwaysApply: false\n---\nValidate schemas.")
for rule in (r1, r2):
    print(f"Validate {rule.name}:", validate_rule(rule))
print("API Sim:", simulate_rule_budget([r1, r2], "src/api/orders.py"))
print("CLI Sim:", simulate_rule_budget([r1, r2], "src/cli/main.py"))
