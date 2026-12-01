CREATE INDEX CONCURRENTLY IF NOT EXISTS idx_orders_pending_only
ON orders (tenant_id, created_at DESC, id DESC)
WHERE status = 'pending';
