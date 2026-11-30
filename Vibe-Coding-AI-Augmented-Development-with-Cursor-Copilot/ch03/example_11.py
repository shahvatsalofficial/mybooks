import re

def check_no_placeholders(text: str) -> list[str]:
    hits = re.findall(r"\b(TODO|TBD|FIXME)\b", text)
    return [f"Unresolved marker found: {m}" for m in hits]

sample = "## Stack\nPython 3.12\n## Constraints\nPin versions.\n## Verification\nRun pytest."
assert check_no_placeholders(sample) == []
assert check_no_placeholders("## Stack\nTBD") == ["Unresolved marker found: TBD"]
print("Placeholder check passed:", check_no_placeholders(sample))
