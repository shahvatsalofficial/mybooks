# cursor_rule_audit/mdc_parser.py
from dataclasses import dataclass

@dataclass(frozen=True)
class MdcRule:
    name: str; description: str; globs: tuple[str, ...]; always_apply: bool; body_tokens: int

def parse_mdc(name: str, raw_text: str) -> MdcRule:
    _, fm, body = raw_text.split("---", 2)
    meta = dict(line.split(":", 1) for line in fm.strip().splitlines() if ":" in line)
    globs = tuple(g.strip().strip("'\"") for g in meta.get("globs", "").strip(" []").split(",") if g.strip())
    return MdcRule(
        name, meta.get("description", "").strip(" '\""), globs,
        meta.get("alwaysApply", "false").strip().lower() == "true", (len(body.strip()) + 3) // 4,
    )
