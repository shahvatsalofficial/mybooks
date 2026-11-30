# recipe_04_diff_scope_guard.py
def check_diff_scope(
    changed_files: dict[str, int], allowed_files: set[str], max_lines: int = 120
) -> list[str]:
    violations: list[str] = []
    for path, delta in changed_files.items():
        if path not in allowed_files:
            violations.append(f"Out-of-scope edit: {path}")
        if delta < 0:
            violations.append(f"Negative line delta ({delta}) in {path}")
    total_delta = sum(abs(d) for d in changed_files.values())
    if total_delta > max_lines:
        violations.append(f"Diff budget exceeded: {total_delta} > {max_lines}")
    return violations
