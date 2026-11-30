# recipe_8_1_release_gate.py
from vibeguard_gate.lockfile_guard import find_hallucinated_imports
from vibeguard_gate.ast_security_scan import scan_source_security
from vibeguard_gate.diff_gate import parse_diff_stats, evaluate_diff_budget

def run_release_gate(src: str, lock: str, diff: str, local: set[str]) -> list[str]:
    errors = [f"Unverified: {p}" for p in find_hallucinated_imports(src, lock, local)]
    for hit in scan_source_security(src):
        errors.append(f"{hit.rule_id} line {hit.line_no}: {hit.detail}")
    ok, msg = evaluate_diff_budget(parse_diff_stats(diff))
    if not ok:
        errors.append(msg)
    return errors
