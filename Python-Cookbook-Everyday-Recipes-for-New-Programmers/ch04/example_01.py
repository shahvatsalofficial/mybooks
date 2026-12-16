import random
import time
from typing import Callable, TypeVar

T = TypeVar("T")


def retry_with_backoff(
    fn: Callable[[], T],
    retry_on: tuple[type[Exception], ...],
    max_attempts: int = 4,
    base_delay: float = 0.5,
    sleep_fn: Callable[[float], None] = time.sleep,
) -> T:
    """Call fn() with exponential backoff and full jitter on transient errors."""
    for attempt in range(1, max_attempts + 1):
        try:
            return fn()
        except retry_on as exc:
            if attempt == max_attempts:
                raise
            cap = base_delay * (2 ** (attempt - 1))
            delay = round(random.uniform(cap * 0.5, cap), 3)
            print(f"Attempt {attempt} failed ({exc}); retrying in {delay}s")
            sleep_fn(delay)
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    calls = {"n": 0}

    def flaky_fetch() -> str:
        calls["n"] += 1
        if calls["n"] < 3:
            raise TimeoutError("upstream read timed out")
        return "200 OK: price=82.50"

    result = retry_with_backoff(
        flaky_fetch,
        retry_on=(TimeoutError,),
        max_attempts=4,
        base_delay=0.2,
        sleep_fn=lambda _: None,  # instant in demo/tests
    )
    print("Final:", result)
