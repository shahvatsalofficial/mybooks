from collections import defaultdict
from typing import Sequence
import strawberry
from strawberry.dataloader import DataLoader
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.models import InvoiceModel, TenantModel


@strawberry.type
class InvoiceType:
    id: strawberry.ID
    tenant_id: str
    amount_cents: int
    status: str


async def load_invoices_by_tenant(
    tenant_ids: list[str], session: AsyncSession
) -> list[list[InvoiceType]]:
    stmt = select(InvoiceModel).where(InvoiceModel.tenant_id.in_(tenant_ids))
    rows = (await session.execute(stmt)).scalars().all()
    grouped: dict[str, list[InvoiceType]] = defaultdict(list)
    for row in rows:
        grouped[row.tenant_id].append(
            InvoiceType(
                id=strawberry.ID(str(row.id)),
                tenant_id=row.tenant_id,
                amount_cents=row.amount_cents,
                status=row.status,
            )
        )
    return [grouped[tid] for tid in tenant_ids]


@strawberry.type
class TenantType:
    id: strawberry.ID
    name: str

    @strawberry.field
    async def invoices(self, info: strawberry.Info) -> list[InvoiceType]:
        loader: DataLoader = info.context["invoice_loader"]
        return await loader.load(str(self.id))


@strawberry.type
class Query:
    @strawberry.field
    async def tenants(self, info: strawberry.Info, limit: int = 20) -> list[TenantType]:
        session: AsyncSession = info.context["session"]
        rows = (await session.execute(select(TenantModel).limit(limit))).scalars().all()
        return [TenantType(id=strawberry.ID(r.id), name=r.name) for r in rows]


schema = strawberry.Schema(query=Query)
