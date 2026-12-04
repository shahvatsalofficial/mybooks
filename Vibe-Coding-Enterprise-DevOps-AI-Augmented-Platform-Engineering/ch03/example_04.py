import re
from typing import Any

SHA40_RE = re.compile(r"^[^@]+@[0-9a-f]{40}$")
BANNED_ENV = {"AWS_SECRET_ACCESS_KEY", "GCP_SA_KEY", "AZURE_CREDENTIALS"}


def is_pinned_action(uses_val: str) -> bool:
    if uses_val.startswith("./") or uses_val.startswith("docker://"):
        return True
    return bool(SHA40_RE.match(uses_val.strip()))
