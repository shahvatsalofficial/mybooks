CREATE INDEX CONCURRENTLY idx_ledger_tenant_created
    ON ledger_entries (tenant_id, created_at DESC)
    WHERE deleted_at IS NULL;
