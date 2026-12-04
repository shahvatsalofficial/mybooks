def validate_triage_command(cmd: str) -> tuple[bool, str]:
    tokens = shlex.split(cmd)
    if not tokens:
        return False, "Empty command rejected"
    if any(tok in UNSAFE_TOKENS for tok in tokens):
        return False, "Shell chaining or --force flag forbidden"
    binary, verb = tokens[0], (tokens[1] if len(tokens) > 1 else "")
    if binary not in READ_ONLY_VERBS or verb not in READ_ONLY_VERBS[binary]:
        return False, f"Command '{binary} {verb}' is not in read-only allowlist"
    return True, "Allowed read-only triage command"
