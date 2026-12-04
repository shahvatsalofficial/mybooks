def check_runbook_lines(commands: list[str]) -> list[str]:
    rejected: list[str] = []
    for cmd in commands:
        ok, reason = validate_triage_command(cmd)
        if not ok:
            rejected.append(f"{cmd}: {reason}")
    return rejected

cmds = ["kubectl get pods", "kubectl patch deploy/api -p '{}'"]
print(check_runbook_lines(cmds))
