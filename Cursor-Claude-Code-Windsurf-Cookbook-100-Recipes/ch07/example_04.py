import asyncio
import tracemalloc
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/internal/diag", tags=["diagnostics"])


@router.get("/heap-diff")
async def capture_heap_diff(window_sec: int = 10, top_n: int = 10) -> dict:
    if not tracemalloc.is_tracing():
        raise HTTPException(status_code=400, detail="tracemalloc is not enabled")

    snap1 = tracemalloc.take_snapshot()
    await asyncio.sleep(min(window_sec, 30))
    snap2 = tracemalloc.take_snapshot()

    diffs = snap2.compare_to(snap1, "lineno")[:top_n]
    allocations = [
        {
            "location": str(stat.traceback[0]),
            "size_diff_kb": round(stat.size_diff / 1024, 2),
            "count_diff": stat.count_diff,
            "total_kb": round(stat.size / 1024, 2),
        }
        for stat in diffs
        if stat.size_diff > 0
    ]
    return {"window_sec": window_sec, "top_growth": allocations}
