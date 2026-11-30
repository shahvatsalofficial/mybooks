# vibeguard_gate/lockfile_guard.py (Part 2: Lockfile Parser)
DEFAULT_ALIASES = {"pyyaml": "yaml", "pillow": "PIL", "scikit-learn": "sklearn"}

def parse_lockfile_packages(
    lock_text: str, aliases: dict[str, str] | None = None
) -> set[str]:
    mapping = {**DEFAULT_ALIASES, **(aliases or {})}
    pkgs: set[str] = set()
    for raw in lock_text.splitlines():
        line = raw.strip().split("#", 1)[0].strip()
        if not line or line.startswith("-"):
            continue
        dist = line.split("==")[0].split(">=")[0].split("[")[0].strip().lower()
        pkgs.add(mapping.get(dist, dist.replace("-", "_")))
    return pkgs
