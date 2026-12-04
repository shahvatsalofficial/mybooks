import math, re

SECRET_PATTERNS = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"ghp_[A-Za-z0-9]{36}"),
    re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
]

def shannon_entropy(token: str) -> float:
    if not token:
        return 0.0
    probs = [token.count(c) / len(token) for c in set(token)]
    return -sum(p * math.log2(p) for p in probs)
