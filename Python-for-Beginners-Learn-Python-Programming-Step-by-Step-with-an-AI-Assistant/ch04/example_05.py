# mutable_default_fix.py — Using None as the safe default sentinel
def add_tag(tag: str, existing_tags: list[str] | None = None) -> list[str]:
    """Return a tag list without sharing mutable state across calls."""
    if existing_tags is None:
        existing_tags = []
    existing_tags.append(tag)
    return existing_tags


first = add_tag("python")
second = add_tag("functions")
print("First :", first)
print("Second:", second)
