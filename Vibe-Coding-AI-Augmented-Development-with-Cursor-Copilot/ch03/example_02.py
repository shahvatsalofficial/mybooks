from pathlib import Path
import re

def lint_copilot_instructions(path: Path, max_lines: int = 60) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    if len(text.splitlines()) > max_lines:
        errors.append(f"Too long: {len(text.splitlines())} lines (max {max_lines})")
    for word in ("clean", "scalable", "best practices", "production-ready"):
        if re.search(rf"\b{re.escape(word)}\b", text, re.IGNORECASE):
            errors.append(f"Vague term '{word}'; replace with a testable rule")
    for req in ("## Stack", "## Constraints", "## Verification"):
        if req not in text:
            errors.append(f"Missing required heading: {req}")
    return errors
