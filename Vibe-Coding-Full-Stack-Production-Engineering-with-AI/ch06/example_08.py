class TimedChaosMock(DeterministicChaosMock):
    def __init__(self, fault_sequence: list[int]) -> None:
        super().__init__(fault_sequence)
        self.events: list[tuple[float, int]] = []

    def record_at(self, timestamp: float, path: str) -> tuple[int, dict, dict]:
        status, headers, body = self.handle_request(path)
        self.events.append((timestamp, status))
        return status, headers, body

    def min_wait_after_429(self) -> float | None:
        for i in range(len(self.events) - 1):
            if self.events[i][1] == 429:
                return self.events[i + 1][0] - self.events[i][0]
        return None
