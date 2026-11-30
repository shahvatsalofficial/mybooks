# precommit_cursor_guard.py
def check_rule_migration(filenames: list[str]) -> list[str]:
    has_legacy = ".cursorrules" in filenames
    has_mdc = any(f.startswith(".cursor/rules/") and f.endswith(".mdc") for f in filenames)
    errors: list[str] = []
    if has_legacy and has_mdc:
        errors.append("Conflict: remove legacy .cursorrules when .cursor/rules/*.mdc is active")
    if ".cursorignore" not in filenames:
        errors.append("Missing .cursorignore at repository root")
    return errors
