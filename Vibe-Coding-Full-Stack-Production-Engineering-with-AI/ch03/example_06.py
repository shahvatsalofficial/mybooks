import re

INLINE_HEX_RE = re.compile(r"style\s*=\s*\{\{[^}]*#[0-9a-fA-F]{3,8}")

def audit_inline_styles(tsx_source: str) -> list[str]:
    """Flag inline React style objects containing raw hex colors."""
    return [f"Inline hex style: {m}" for m in INLINE_HEX_RE.findall(tsx_source)]
