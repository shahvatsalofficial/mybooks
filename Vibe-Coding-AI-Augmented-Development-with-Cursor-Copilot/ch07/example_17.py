# remediated_retry.py
import random
import time

def retry_with_jitter(fn, max_attempts: int = 2, base_delay: float = 0.2):
    for attempt in range(max_attempts):
        try:
            return fn()
        except TimeoutError:
            if attempt == max_attempts - 1:
                raise
            jitter = random.uniform(0.0, 0.1)
            time.sleep(base_delay * (2 ** attempt) + jitter)
