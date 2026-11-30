import fnmatch
import re

def resolve_instructions(target: str, files: dict[str, str]) -> list[str]:
    active: list[str] = [files["root"].strip()] if "root" in files else []
    for name, body in sorted(files.items()):
        if name == "root":
            continue
        match = re.search(r"^applyTo:\s*['\"]?([^'\"\n]+)['\"]?", body, re.MULTILINE)
        if match and fnmatch.fnmatch(target, match.group(1).strip()):
            stripped = re.sub(r"^---.*?---\s*", "", body, count=1, flags=re.DOTALL)
            active.append(stripped.strip())
    return active
