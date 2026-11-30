# Before (vulnerable to NTP backward/forward steps):
def is_expired_unsafe(created_wall_ts: float, ttl_s: float, now_wall: float) -> bool:
    return (now_wall - created_wall_ts) > ttl_s

# After (monotonic elapsed-time guard):
import time

def is_expired_safe(created_mono_ts: float, ttl_s: float) -> bool:
    if ttl_s <= 0:
        raise ValueError("ttl_s must be positive")
    return (time.monotonic() - created_mono_ts) > ttl_s
