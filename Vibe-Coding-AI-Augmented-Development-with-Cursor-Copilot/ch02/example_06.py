# recipe_01_mdc_keys.py
def lint_mdc_frontmatter(raw_text: str) -> list[str]:
    if not raw_text.startswith("---"):
        return ["Missing opening YAML frontmatter delimiter '---'"]
    parts = raw_text.split("---", 2)
    if len(parts) < 3:
        return ["Missing closing YAML frontmatter delimiter '---'"]
    keys = {line.split(":", 1)[0].strip() for line in parts[1].splitlines() if ":" in line}
    missing = [req for req in ("description", "alwaysApply") if req not in keys]
    return [f"Missing required key: {k}" for k in missing]

bad_mdc = "---\nglobs: ['*.py']\n---\nUse strict typing."
print("Lint result:", lint_mdc_frontmatter(bad_mdc))
