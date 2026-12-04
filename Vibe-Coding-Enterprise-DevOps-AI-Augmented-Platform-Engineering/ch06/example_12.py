import re

BASH_FENCE_RE = re.compile(r"\x60\x60\x60bash\n(.*?)\x60\x60\x60", flags=re.DOTALL)

def validate_runbook_markdown(markdown_text: str) -> dict[str, list[str]]:
    valid: list[str] = []
    rejected: list[str] = []
    for block in BASH_FENCE_RE.findall(markdown_text):
        for raw_line in block.strip().splitlines():
            cmd = raw_line.strip()
            if cmd and not cmd.startswith("#"):
                ok, msg = validate_triage_command(cmd)
                (valid if ok else rejected).append(f"{cmd} -> {msg}")
    return {"valid": valid, "rejected": rejected}
