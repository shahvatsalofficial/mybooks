ALTER TABLE "UsageEvent" ADD COLUMN IF NOT EXISTS "promptTokens" integer;

CREATE OR REPLACE FUNCTION sync_prompt_tokens() RETURNS trigger AS $$
BEGIN
  NEW."promptTokens" := COALESCE(NEW."promptTokens", NEW."tokensIn");
  RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_sync_prompt_tokens
  BEFORE INSERT OR UPDATE ON "UsageEvent"
  FOR EACH ROW EXECUTE FUNCTION sync_prompt_tokens();
