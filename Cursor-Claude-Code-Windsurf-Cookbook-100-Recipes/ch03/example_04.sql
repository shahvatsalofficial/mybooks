CREATE TABLE "LedgerEntry" (
  "id" uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  "tenantId" uuid NOT NULL REFERENCES "Tenant"("id"),
  "direction" text NOT NULL CHECK ("direction" IN ('CREDIT', 'DEBIT')),
  "amountUsd" numeric(18, 6) NOT NULL CHECK ("amountUsd" > 0),
  "referenceId" text NOT NULL,
  "createdAt" timestamptz NOT NULL DEFAULT now()
);
CREATE INDEX "LedgerEntry_tenant_idx" ON "LedgerEntry" ("tenantId", "createdAt" DESC);
