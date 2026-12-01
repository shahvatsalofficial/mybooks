class DeterministicChaosMock:
    def __init__(self, fault_sequence: list[int]) -> None:
        self.fault_sequence = list(fault_sequence)
        self.calls = 0

    def handle_request(self, path: str) -> tuple[int, dict, dict]:
        idx = self.calls
        self.calls += 1
        code = self.fault_sequence[idx] if idx < len(self.fault_sequence) else 200
        if code == 429:
            return 429, {"Retry-After": "2"}, {"error": "rate_limited", "path": path}
        if code == 503:
            return 503, {}, {"error": "upstream_unavailable", "path": path}
        return 200, {}, {"status": "ok", "attempt": self.calls}
