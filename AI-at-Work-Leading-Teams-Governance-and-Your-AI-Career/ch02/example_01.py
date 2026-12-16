import re

PATTERNS = {
    "EMAIL": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
    "PHONE": r"\b(?:\+?1[-.\s]?)?\(?\d{3}\)?[-.\s]\d{3}[-.\s]\d{4}\b",
    "TAX_ID": r"\b\d{2,3}-\d{2}-\d{4}\b",
    "ACCT": r"\bACCT-\d{6,10}\b",
}

def redact_text(raw: str) -> str:
    cleaned = raw
    for label, pattern in PATTERNS.items():
        cleaned = re.sub(pattern, f"[REDACTED_{label}]", cleaned)
    return cleaned

sample = "Driver Priya S. (priya@carrier-example.com, 303-555-0192) reported ACCT-8849201 delay; ref 123-45-6789."
print(redact_text(sample))
