# vibeguard_debug/self_heal.py (Part 4: Candidate Evaluator)
def _evaluate_candidate(
    candidate: str, verify_fn: Callable[[str], tuple[bool, str]]
) -> tuple[bool, str]:
    try:
        if has_broad_suppression(candidate):
            return False, "Rejected: broad exception suppression detected"
    except SyntaxError as exc:
        return False, f"SyntaxError: {exc.msg} at line {exc.lineno}"
    return verify_fn(candidate)
