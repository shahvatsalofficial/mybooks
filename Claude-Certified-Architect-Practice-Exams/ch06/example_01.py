import re

EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
SSN_RE = re.compile(r"\b\d{3}-\d{2}-\d{4}\b")

def redact_pii(text: str) -> tuple[str, int]:
    cleaned, email_hits = EMAIL_RE.subn("[REDACTED_EMAIL]", text)
    cleaned, ssn_hits = SSN_RE.subn("[REDACTED_SSN]", cleaned)
    return cleaned, email_hits + ssn_hits

msg = "Contact alice@example.com regarding SSN 123-45-6789."
print(redact_pii(msg))
