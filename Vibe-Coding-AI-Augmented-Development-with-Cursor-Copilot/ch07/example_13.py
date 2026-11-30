# vibeguard_debug/self_heal.py (Part 5: Complete Bounded Loop)
def run_bounded_self_heal(
    orig: str, err: str, propose: Callable[[str, str, int], str],
    verify: Callable[[str], tuple[bool, str]], max_retries: int = 3,
) -> HealResult:
    seen, curr = set(), orig
    for attempt in range(1, max_retries + 1):
        cand = propose(curr, err, attempt)
        digest = hashlib.sha256(cand.encode("utf-8")).hexdigest()
        if digest in seen: return HealResult(False, attempt, orig, "Oscillation")
        seen.add(digest)
        ok, err = _evaluate_candidate(cand, verify)
        if ok: return HealResult(True, attempt, cand, "Verified")
        curr = cand
    return HealResult(False, max_retries, orig, f"Halted: {err}")
