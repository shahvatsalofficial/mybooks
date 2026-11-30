# exercise_stretch_gate.py
from recipe_01_spec_validator import ContractSpec, validate_contract
from recipe_02_ast_guard import audit_python_ast
from exercise_build_length_guard import check_function_lengths

def run_pre_accept_gate(source: str, spec: ContractSpec) -> dict[str, object]:
    errors = validate_contract(spec)
    errors.extend(audit_python_ast(source))
    errors.extend(check_function_lengths(source, max_lines=15))
    return {"approved": len(errors) == 0, "errors": errors}

good_spec: ContractSpec = {
    "symbol": "score", "params": {"n": "int"}, "raises": "ValueError", "max_diff_lines": 20
}
print(run_pre_accept_gate("def score(n: int) -> int:\n    return n * 2\n", good_spec))
