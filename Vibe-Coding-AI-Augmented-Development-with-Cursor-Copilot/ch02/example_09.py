# recipe_04_mdc_scope_extractor.py
def extract_glob_scope(raw_mdc: str) -> dict[str, object]:
    _, fm, body = raw_mdc.split("---", 2)
    lines = dict(line.split(":", 1) for line in fm.strip().splitlines() if ":" in line)
    raw_globs = lines.get("globs", "[]").strip(" []")
    globs = [g.strip().strip("'\"") for g in raw_globs.split(",") if g.strip()]
    return {"globs": globs, "always_apply": lines.get("alwaysApply", "false").strip(), "body_chars": len(body.strip())}

sample_rule = "---\ndescription: API\nglobs: [\"src/api/**/*.py\"]\nalwaysApply: false\n---\n- Validate payloads."
print("Scope:", extract_glob_scope(sample_rule))
