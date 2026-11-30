# recipe_8_3_entropy_scan.py
import math

def shannon_entropy(text: str) -> float:
    if not text:
        return 0.0
    counts = {ch: text.count(ch) for ch in set(text)}
    return -sum((c / len(text)) * math.log2(c / len(text)) for c in counts.values())

def is_likely_secret(literal: str, threshold: float = 4.2) -> bool:
    if len(literal) < 20 or " " in literal:
        return False
    return shannon_entropy(literal) >= threshold

print(is_likely_secret("AKIAIOSFODNN7EXAMPLE9988"))
