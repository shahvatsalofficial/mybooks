from datetime import datetime, timezone
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import PayoutJob


async def claim_pending_jobs(session: AsyncSession, worker_id: str, batch_size: int = 10) -> list[PayoutJob]:
    stmt = (
        select(PayoutJob)
        .where(PayoutJob.status == "PENDING")
        .order_by(PayoutJob.created_at.asc())
        .limit(batch_size)
        .with_for_update(skip_locked=True)
    )
    jobs = list((await session.execute(stmt)).scalars().all())
    if not jobs:
        return []

    job_ids = [j.id for j in jobs]
    now = datetime.now(timezone.utc)
    await session.execute(
        update(PayoutJob)
        .where(PayoutJob.id.in_(job_ids))
        .values(status="PROCESSING", worker_id=worker_id, locked_at=now)
    )
    await session.commit()
    return jobs
