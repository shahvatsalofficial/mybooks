import re

def pack_fim_context(prefix: str, suffix: str, tabs: dict[str, str], budget: int = 1200) -> str:
    tokens = lambda s: set(re.findall(r"[A-Za-z_][A-Za-z0-9_]{2,}", s))
    anchor = tokens(prefix[-600:] + suffix[:300])
    scored = []
    for name, body in tabs.items():
        cand = tokens(body)
        score = len(anchor & cand) / max(1, len(anchor | cand))
        scored.append((score, name, body[:400]))
    packed = [f"# ref: {n}\n{b}" for _, n, b in sorted(scored, reverse=True)[:2]]
    header = "\n".join(packed)[: budget // 2]
    rem = budget - len(header)
    return f"{header}\n<PRE>{prefix[-(rem * 2 // 3):]}<SUF>{suffix[: rem // 3]}<MID>"
