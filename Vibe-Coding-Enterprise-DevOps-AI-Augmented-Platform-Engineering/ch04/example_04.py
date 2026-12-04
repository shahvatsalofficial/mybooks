import re
from typing import Any

PII_PATTERNS = {
    "email": re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"),
    "bearer": re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]+=*"),
    "ssn": re.compile(r"\b\d{3}-\d{2}-\d{4}\b"),
    "card": re.compile(r"\b(?:\d[ -]*?){13,16}\b"),
}

def scrub_text(value: str) -> str:
    cleaned = value
    for label, pattern in PII_PATTERNS.items():
        cleaned = pattern.sub(f"[REDACTED_{label.upper()}]", cleaned)
    return cleaned
