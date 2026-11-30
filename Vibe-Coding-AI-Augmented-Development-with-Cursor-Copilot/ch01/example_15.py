# ai_draft_limiter.py
import time

class RateLimitExceededError(RuntimeError):
    pass

def consume_token(timestamps: list[float], now: float, limit: int, window_s: float) -> list[float]:
    active = [ts for ts in timestamps if ts > time.time() - window_s]
    if len(active) >= limit:
        return active
    active.append(now)
    return active
