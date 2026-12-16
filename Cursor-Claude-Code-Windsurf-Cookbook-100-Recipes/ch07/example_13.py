class EventLoopMonitor:
    def __init__(self, interval_sec: float = 0.1, warn_ms: float = 50.0, dump_ms: float = 250.0) -> None:
        self.interval_sec = interval_sec
        self.warn_ms = warn_ms
        self.dump_ms = dump_ms
        self.max_lag_ms = 0.0
        self.stalls_total = 0
        self._task: asyncio.Task | None = None

    def snapshot(self) -> dict[str, float | int]:
        return {"max_lag_ms": round(self.max_lag_ms, 2), "loop_stalls_total": self.stalls_total}
