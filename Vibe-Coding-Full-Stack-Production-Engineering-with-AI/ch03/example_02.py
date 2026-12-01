import json
import re
from pathlib import Path

HEX_RE = re.compile(r"(?:bg|text|border)-\[#[0-9a-fA-F]{3,8}\]")
PX_RE = re.compile(r"\b(?:w|h|p|m|gap)-\[\d+px\]")

def audit_tokens(tsx_source: str, tokens_path: Path) -> list[str]:
    """Return design-token violations found in AI-generated TSX."""
    tokens = json.loads(tokens_path.read_text(encoding="utf-8"))
    allowed_hex = {v.lower() for v in tokens["colors"].values()}
    errors = [f"Arbitrary hex: {m}" for m in HEX_RE.findall(tsx_source)
              if m.split("[")[1][:-1].lower() not in allowed_hex]
    errors.extend(f"Arbitrary px: {m}" for m in PX_RE.findall(tsx_source))
    return errors
