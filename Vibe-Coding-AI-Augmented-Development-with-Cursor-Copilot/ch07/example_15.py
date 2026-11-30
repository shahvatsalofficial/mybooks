# recipe_7_2_log_scrubber.py
import re

SECRET_PATTERNS = (
    (re.compile(r"Bearer\s+[A-Za-z0-9\-._~+/]+=*"), "Bearer [REDACTED]"),
    (re.compile(r"sk-[A-Za-z0-9]{16,}"), "[REDACTED_KEY]"),
    (re.compile(r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+"), "[EMAIL]"),
)

def scrub_log_text(raw_text: str) -> str:
    for pattern, replacement in SECRET_PATTERNS:
        raw_text = pattern.sub(replacement, raw_text)
    return raw_text

print(scrub_log_text("Auth failed for dev@acme.io using Bearer eyJhbGciOi.Token123"))
