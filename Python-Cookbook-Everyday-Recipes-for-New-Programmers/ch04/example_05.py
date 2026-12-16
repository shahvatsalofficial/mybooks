import time
from typing import Callable, TypeVar

T = TypeVar("T")


class SimpleCircuitBreaker:
    def __init__(self, failure_threshold: int = 3, cooldown_seconds: float = 30.0) -> None:
        self.failure_threshold = failure_threshold
        self.cooldown_seconds = cooldown_seconds
        self.failures = 0
        self.opened_at: float | None = None

    def call(self, fn: Callable[[], T]) -> T:
        if self.opened_at is not None:
            if (time.monotonic() - self.opened_at) < self.cooldown_seconds:
                raise RuntimeError("Circuit OPEN: skipping upstream call")
            self.opened_at = None
            self.failures = 0

        try:
            result = fn()
        except Exception:
            self.failures += 1
            if self.failures >= self.failure_threshold:
                self.opened_at = time.monotonic()
            raise
        self.failures = 0
        return result


if __name__ == "__main__":
    cb = SimpleCircuitBreaker(failure_threshold=2, cooldown_seconds=10.0)
    for step in range(1, 4):
        try:
            cb.call(lambda: (_ for _ in ()).throw(ConnectionError("503")))
        except Exception as err:
            print(f"Step {step}: {err}")
