-- Step 1: Metadata-only lock (milliseconds); enforces rule on new writes
ALTER TABLE "UsageEvent"
  ADD CONSTRAINT "UsageEvent_tokensIn_nonneg"
  CHECK ("tokensIn" >= 0) NOT VALID;

-- Step 2: ShareUpdateExclusiveLock (allows concurrent SELECT/INSERT/UPDATE)
ALTER TABLE "UsageEvent"
  VALIDATE CONSTRAINT "UsageEvent_tokensIn_nonneg";
