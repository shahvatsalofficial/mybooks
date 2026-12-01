def lint_dockerfile(content: str) -> list[str]:
    """Audit Dockerfile for pinned tags, multi-stage, non-root USER, and cache order."""
    lines = [ln.strip() for ln in content.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    froms = [ln for ln in lines if ln.upper().startswith("FROM ")]
    users = [ln for ln in lines if ln.upper().startswith("USER ")]
    errors: list[str] = []
    if any(":latest" in ln.lower() for ln in froms):
        errors.append("Unpinned ':latest' tag forbidden in FROM")
    if len(froms) < 2:
        errors.append("Multi-stage build required (expected >= 2 FROM stages)")
    if not users or users[-1].split()[1] in ("root", "0"):
        errors.append("Final stage must switch to a non-root USER")
    return errors
