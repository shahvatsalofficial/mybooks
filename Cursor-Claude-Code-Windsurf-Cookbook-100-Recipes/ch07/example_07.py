import logging
import time
from sqlalchemy import event
from sqlalchemy.ext.asyncio import AsyncEngine
from app.middleware.correlation import trace_id_ctx

logger = logging.getLogger("pulse.diagnostics.pool")


def attach_pool_watchers(engine: AsyncEngine, slow_checkout_sec: float = 5.0) -> None:
    sync_engine = engine.sync_engine

    @event.listens_for(sync_engine, "checkout")
    def on_checkout(dbapi_conn, conn_record, conn_proxy):
        conn_record.info["checked_out_at"] = time.monotonic()
        conn_record.info["trace_id"] = trace_id_ctx.get()

    @event.listens_for(sync_engine, "checkin")
    def on_checkin(dbapi_conn, conn_record):
        started = conn_record.info.pop("checked_out_at", None)
        trace_id = conn_record.info.pop("trace_id", "unknown")
        if started is not None:
            held_sec = time.monotonic() - started
            if held_sec > slow_checkout_sec:
                logger.error("slow_db_checkout held_sec=%.2f trace_id=%s", held_sec, trace_id)
