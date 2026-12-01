CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_orders_tenant_status_seek
ON orders (tenant_id, status, created_at DESC, id DESC)
INCLUDE (total_cents, currency);
