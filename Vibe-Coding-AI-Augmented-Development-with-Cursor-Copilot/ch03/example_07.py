import shlex

DESTRUCTIVE = {"--delete", "--force", "-D", "prune"}
DRY_FLAGS = {"--dry-run", "-n", "--plan"}

def guard_copilot_cli(cmd: str) -> tuple[bool, str]:
    parts = shlex.split(cmd)
    if not parts or parts[0] in {"rm", "mkfs", "dd"}:
        return False, "Blocked destructive binary"
    has_risk = any(flag in parts for flag in DESTRUCTIVE)
    has_dry = any(flag in parts for flag in DRY_FLAGS)
    if has_risk and not has_dry:
        return False, "Destructive flag requires --dry-run or -n first"
    return True, f"Approved ({len(parts)} args): {parts[0]}"
