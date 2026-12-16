import asyncio
import logging
import sys
import time
import traceback

logger = logging.getLogger("pulse.diagnostics.loop")


class EventLoopMonitor:
    def __init__(self, interval_sec: float = 0.1, warn_ms: float = 50.0, dump_ms: float = 250.0) -> None:
        self.interval_sec = interval_sec
        self.warn_ms = warn_ms
        self.dump_ms = dump_ms
        self.max_lag_ms = 0.0
        self._task: asyncio.Task | None = None

    async def _run(self) -> None:
        while True:
            t0 = time.perf_counter()
            await asyncio.sleep(self.interval_sec)
            lag_ms = max(0.0, (time.perf_counter() - t0 - self.interval_sec) * 1000.0)
            if lag_ms > self.max_lag_ms:
                self.max_lag_ms = lag_ms
            if lag_ms >= self.dump_ms:
                frames = [
                    "".join(traceback.format_stack(task.get_stack()[-1]))
                    for task in asyncio.all_tasks()
                    if task.get_stack()
                ]
                logger.error("event_loop_stall lag_ms=%.2f active_tasks=%d frames=%s", lag_ms, len(frames), frames[:3])
            elif lag_ms >= self.warn_ms:
                logger.warning("event_loop_lag lag_ms=%.2f", lag_ms)

    def start(self) -> None:
        self._task = asyncio.create_task(self._run(), name="event-loop-monitor")

    async def stop(self) -> None:
        if self._task:
            self._task.cancel()
            try:
                await self._task
            except asyncio.CancelledError:
                pass
