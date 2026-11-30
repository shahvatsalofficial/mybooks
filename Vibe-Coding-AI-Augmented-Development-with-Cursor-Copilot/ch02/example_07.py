# recipe_02_glob_overlap.py
def find_glob_overlaps(rule_globs: dict[str, tuple[str, ...]]) -> list[str]:
    seen: dict[str, str] = {}
    overlaps: list[str] = []
    for rule_name, globs in rule_globs.items():
        for pattern in globs:
            if pattern in seen:
                overlaps.append(f"Glob '{pattern}' shared by {seen[pattern]} and {rule_name}")
            else:
                seen[pattern] = rule_name
    return overlaps

sample = {"10-api.mdc": ("src/api/*.py",), "20-auth.mdc": ("src/api/*.py", "src/auth/*.py")}
print("Overlaps:", find_glob_overlaps(sample))
