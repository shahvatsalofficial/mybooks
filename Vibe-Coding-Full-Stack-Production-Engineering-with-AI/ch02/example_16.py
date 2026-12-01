def load_tenant_ledger(conn: sqlite3.Connection, tenant_ids: list[int]) -> list[tuple]:
    placeholders = ",".join("?" for _ in tenant_ids)
    sql = f"SELECT id, tenant_id, amount_cents FROM ledger_entries WHERE tenant_id IN ({placeholders})"
    return conn.execute(sql, tenant_ids).fetchall()
