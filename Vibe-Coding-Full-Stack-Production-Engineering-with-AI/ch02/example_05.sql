CREATE INDEX CONCURRENTLY idx_orders_tenant_cover
    ON orders (tenant_id, status)
    INCLUDE (total_cents, currency)
    WHERE deleted_at IS NULL;
