import re

STORE_FETCH_RE = re.compile(r"create\s*\([\s\S]{0,400}?\b(fetch|axios|useQuery)\b")
EFFECT_MIRROR_RE = re.compile(r"useEffect\s*\([\s\S]{0,300}?\bset[A-Z]\w*\s*\(\s*data\b")

def audit_state_boundary(tsx_source: str) -> list[str]:
    """Detect server-cache leakage into client state stores."""
    findings: list[str] = []
    if STORE_FETCH_RE.search(tsx_source):
        findings.append("VIOLATION: Client store contains async server fetch.")
    if EFFECT_MIRROR_RE.search(tsx_source):
        findings.append("VIOLATION: useEffect mirrors query data into local state.")
    return findings
