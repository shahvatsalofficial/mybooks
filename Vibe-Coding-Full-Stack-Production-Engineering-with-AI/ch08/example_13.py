from pathlib import Path


def check_dockerignore(context_dir: Path) -> list[str]:
    """Ensure .dockerignore exists and excludes .env and .git."""
    ignore_file = context_dir / ".dockerignore"
    if not ignore_file.exists():
        return ["Missing .dockerignore in build context"]
    entries = {ln.strip() for ln in ignore_file.read_text(encoding="utf-8").splitlines()}
    missing = [pat for pat in (".env", ".git") if pat not in entries]
    return [f".dockerignore missing required entry: {pat}" for pat in missing]
