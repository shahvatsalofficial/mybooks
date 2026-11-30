import shlex

BANNED_BINS = {"rm", "mkfs", "dd", "shutdown", "reboot"}
DANGEROUS_TOKENS = {"|", "&&", ";", "`", "$(", ">", ">>"}

def validate_cli_command(cmd: str) -> tuple[bool, str]:
    if any(tok in cmd for tok in DANGEROUS_TOKENS):
        return False, "Blocked shell chaining or redirection operator"
    try:
        parts = shlex.split(cmd)
    except ValueError as exc:
        return False, f"Unbalanced quotes: {exc}"
    if not parts or parts[0] in BANNED_BINS:
        return False, f"Blocked or empty binary: {parts[:1]}"
    return True, "Safe for argument-list execution"
