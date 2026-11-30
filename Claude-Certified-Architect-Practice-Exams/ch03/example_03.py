import json

class ToolCircuitBreaker:
    def __init__(self, limit: int = 2) -> None:
        self.limit = limit
        self.failures: dict[str, int] = {}

    def record(self, name: str, args: dict, is_error: bool) -> None:
        key = f"{name}:{json.dumps(args, sort_keys=True)}"
        if not is_error:
            self.failures.pop(key, None)
            return
        self.failures[key] = self.failures.get(key, 0) + 1
        if self.failures[key] >= self.limit:
            raise RuntimeError(f"Circuit open for {name}")
