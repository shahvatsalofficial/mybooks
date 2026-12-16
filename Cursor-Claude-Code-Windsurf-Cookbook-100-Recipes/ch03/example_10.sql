CREATE TABLE "UsageEventArchive" (
  "id" uuid NOT NULL,
  "tenantId" uuid NOT NULL,
  "costUsd" numeric(18, 6) NOT NULL,
  "createdAt" timestamptz NOT NULL,
  PRIMARY KEY ("id", "createdAt")
) PARTITION BY RANGE ("createdAt");

CREATE TABLE "UsageEventArchive_2026_12" PARTITION OF "UsageEventArchive"
  FOR VALUES FROM ('2026-12-01') TO ('2027-01-01');
