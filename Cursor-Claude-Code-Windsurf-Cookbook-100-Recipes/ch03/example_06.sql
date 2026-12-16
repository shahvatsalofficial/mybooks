SET lock_timeout = '2s';
CREATE INDEX CONCURRENTLY IF NOT EXISTS "UsageEvent_model_created_idx"
  ON "UsageEvent" ("tenantId", "createdAt" DESC)
  INCLUDE ("costUsd");
