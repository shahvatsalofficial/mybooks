import pytest
from sqlalchemy import event
from app.graphql.schema import load_invoices_by_tenant, schema
from strawberry.dataloader import DataLoader


@pytest.mark.asyncio
async def test_graphql_tenants_avoids_n_plus_one(db_session, async_engine, seed_20_tenants):
    executed_queries: list[str] = []

    def capture_sql(conn, cursor, statement, parameters, context, executemany):
        executed_queries.append(statement)

    event.listen(async_engine.sync_engine, "before_cursor_execute", capture_sql)
    try:
        loader = DataLoader(load_fn=lambda ids: load_invoices_by_tenant(ids, db_session))
        result = await schema.execute(
            "{ tenants(limit: 20) { id name invoices { id amountCents } } }",
            context_value={"session": db_session, "invoice_loader": loader},
        )
    finally:
        event.remove(async_engine.sync_engine, "before_cursor_execute", capture_sql)

    assert result.errors is None
    assert len(result.data["tenants"]) == 20
    assert len(executed_queries) == 2, f"N+1 regression detected: {len(executed_queries)} queries"
