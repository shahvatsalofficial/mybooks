import ast
import math

SENSITIVE_NAMES = {"api_key", "secret", "token", "password", "private_key"}

def shannon_entropy(value: str) -> float:
    if not value:
        return 0.0
    probs = [value.count(ch) / len(value) for ch in set(value)]
    return -sum(p * math.log2(p) for p in probs)
