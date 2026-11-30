# recipe_01_spec_validator.py
from typing import TypedDict

class ContractSpec(TypedDict):
    symbol: str; params: dict[str, str]; raises: str; max_diff_lines: int

def validate_contract(spec: ContractSpec) -> list[str]:
    issues: list[str] = []
    if not spec["symbol"].isidentifier(): issues.append("invalid symbol")
    if not spec["params"]: issues.append("params cannot be empty")
    if not spec["raises"].endswith("Error"): issues.append("raises must end with Error")
    if not (5 <= spec["max_diff_lines"] <= 120): issues.append("max_diff_lines out of 5..120")
    return issues
