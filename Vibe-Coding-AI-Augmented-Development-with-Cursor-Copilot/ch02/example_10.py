# recipe_05_composer_guard.py
def check_composer_patch(
    line_deltas: dict[str, tuple[int, int]], protected_prefixes: tuple[str, ...]
) -> list[str]:
    alerts: list[str] = []
    for path, (old_lines, new_lines) in line_deltas.items():
        if path.startswith(protected_prefixes):
            alerts.append(f"Protected path modified: {path}")
        if old_lines > 0 and (old_lines - new_lines) / old_lines > 0.40:
            alerts.append(f"Suspicious truncation in {path}: {old_lines}->{new_lines} lines")
    return alerts

patch = {"src/auth/deps.py": (180, 95), "tests/contracts/test_auth.py": (40, 42)}
print("Composer alerts:", check_composer_patch(patch, ("tests/contracts/",)))
