# verified_limiter.py
class RateLimitExceededError(RuntimeError):
    pass

def consume_token(timestamps: list[float], now: float, limit: int, window_s: float) -> list[float]:
    if limit <= 0:
        raise ValueError("limit must be positive")
    cutoff = now - window_s
    active = [ts for ts in timestamps if ts > cutoff]
    if len(active) >= limit:
        raise RateLimitExceededError(f"Limit {limit} reached")
    return active + [now]

print("After 1st call:", consume_token([10.0], now=12.0, limit=2, window_s=5.0))
