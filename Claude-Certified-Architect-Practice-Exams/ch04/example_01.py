from pathlib import Path

def validate_claude_md(path: Path, max_lines: int = 200) -> list[str]:
    issues: list[str] = []
    if not path.exists():
        return [f"Missing instruction file: {path}"]
    lines = path.read_text(encoding="utf-8").splitlines()
    if len(lines) > max_lines:
        issues.append(f"{path} has {len(lines)} lines (limit {max_lines})")
    for idx, line in enumerate(lines, start=1):
        if "FIXME" in line or "PLACEHOLDER" in line:
            issues.append(f"{path}:{idx} contains unresolved marker")
    return issues
