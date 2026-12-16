from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import AccountBalance


async def transfer_funds(
    session: AsyncSession, source_id: str, target_id: str, amount_cents: int
) -> None:
    if source_id == target_id or amount_cents <= 0:
        raise ValueError("Invalid transfer parameters")

    first_id, second_id = sorted([source_id, target_id])
    stmt = (
        select(AccountBalance)
        .where(AccountBalance.id.in_([first_id, second_id]))
        .order_by(AccountBalance.id.asc())
        .with_for_update()
    )
    accounts = {row.id: row for row in (await session.execute(stmt)).scalars().all()}
    source = accounts[source_id]
    target = accounts[target_id]

    if source.balance_cents < amount_cents:
        raise ValueError("Insufficient balance")

    source.balance_cents -= amount_cents
    target.balance_cents += amount_cents
    await session.commit()
