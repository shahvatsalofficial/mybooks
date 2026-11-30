# verify_recipe_01.py
from recipe_01_spec_validator import ContractSpec, validate_contract

good: ContractSpec = {
    "symbol": "apply_rate_limit",
    "params": {"user_id": "str", "limit": "int"},
    "raises": "RateLimitExceededError",
    "max_diff_lines": 45,
}
bad: ContractSpec = {"symbol": "bad-name", "params": {}, "raises": "Exception", "max_diff_lines": 500}
print("GOOD:", validate_contract(good))
print("BAD:", validate_contract(bad))
