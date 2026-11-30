import random

def compute_backoff_seconds(
    attempt: int, base: float = 0.5, cap: float = 32.0,
    retry_after: float | None = None, rng: random.Random | None = None,
) -> float:
    if retry_after is not None and retry_after > 0:
        return min(retry_after, cap)
    ceiling = min(cap, base * (2 ** attempt))
    generator = rng if rng is not None else random
    return round(generator.uniform(0.0, ceiling), 3)

print(compute_backoff_seconds(attempt=3, rng=random.Random(42)))
