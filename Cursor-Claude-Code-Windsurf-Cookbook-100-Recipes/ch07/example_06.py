# services/gateway/app/main.py (lifespan wiring)
from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.clients.webhook_sender import create_shared_http_client
from app.diagnostics.loop_monitor import EventLoopMonitor


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.http_client = create_shared_http_client()
    monitor = EventLoopMonitor(interval_sec=0.1, warn_ms=50.0, dump_ms=250.0)
    monitor.start()
    app.state.loop_monitor = monitor
    try:
        yield
    finally:
        await monitor.stop()
        await app.state.http_client.aclose()
