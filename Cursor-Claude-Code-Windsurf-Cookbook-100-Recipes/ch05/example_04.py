import base64
import json
from datetime import datetime
from uuid import UUID
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import and_, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.db import get_session
from app.models import LedgerEntry

router = APIRouter(prefix="/v1/ledger", tags=["ledger"])


def encode_cursor(created_at: datetime, row_id: UUID) -> str:
    raw = json.dumps({"ts": created_at.isoformat(), "id": str(row_id)})
    return base64.urlsafe_b64encode(raw.encode("utf-8")).decode("ascii")


def decode_cursor(cursor: str) -> tuple[datetime, UUID]:
    try:
        data = json.loads(base64.urlsafe_b64decode(cursor.encode("ascii")).decode("utf-8"))
        return datetime.fromisoformat(data["ts"]), UUID(data["id"])
    except Exception as exc:
        raise HTTPException(status_code=400, detail="Invalid pagination cursor") from exc


@router.get("/entries")
async def list_ledger_entries(
    tenant_id: str,
    cursor: str | None = None,
    limit: int = Query(50, ge=1, le=200),
    session: AsyncSession = Depends(get_session),
) -> dict:
    stmt = select(LedgerEntry).where(LedgerEntry.tenant_id == tenant_id)
    if cursor:
        cursor_ts, cursor_id = decode_cursor(cursor)
        stmt = stmt.where(
            or_(
                LedgerEntry.created_at < cursor_ts,
                and_(LedgerEntry.created_at == cursor_ts, LedgerEntry.id < cursor_id),
            )
        )
    stmt = stmt.order_by(LedgerEntry.created_at.desc(), LedgerEntry.id.desc()).limit(limit + 1)
    rows = (await session.execute(stmt)).scalars().all()

    has_more = len(rows) > limit
    items = rows[:limit]
    next_cursor = encode_cursor(items[-1].created_at, items[-1].id) if has_more and items else None

    return {
        "items": [{"id": str(r.id), "amount_cents": r.amount_cents, "created_at": r.created_at.isoformat()} for r in items],
        "next_cursor": next_cursor,
        "has_more": has_more,
    }
