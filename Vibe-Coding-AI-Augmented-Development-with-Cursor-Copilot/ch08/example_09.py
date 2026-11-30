# vibeguard_gate/diff_gate.py (Part 2: Churn Counter)
def parse_diff_stats(diff_text: str) -> DiffStats:
    files, added, removed = 0, 0, 0
    for line in diff_text.splitlines():
        if line.startswith("diff --git "):
            files += 1
        elif line.startswith("+") and not line.startswith("+++"):
            if line[1:].strip():
                added += 1
        elif line.startswith("-") and not line.startswith("---"):
            if line[1:].strip():
                removed += 1
    return DiffStats(files, added, removed)
