# vibeguard_gate/diff_gate.py (Part 3: Budget Evaluator)
def evaluate_diff_budget(
    stats: DiffStats, max_files: int = 8, max_churn: int = 350
) -> tuple[bool, str]:
    reasons: list[str] = []
    if stats.files_changed > max_files:
        reasons.append(f"files {stats.files_changed} > {max_files}")
    if stats.total_churn > max_churn:
        reasons.append(f"churn {stats.total_churn} > {max_churn}")
    if reasons:
        return False, "SPLIT_REQUIRED: " + ", ".join(reasons)
    return True, f"APPROVED: {stats.files_changed} files, {stats.total_churn} lines"
