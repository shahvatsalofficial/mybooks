SET LOCAL lock_timeout = '2000ms';
SET LOCAL statement_timeout = '5000ms';
ALTER TABLE ledger_entries DROP COLUMN IF EXISTS amount_display;
