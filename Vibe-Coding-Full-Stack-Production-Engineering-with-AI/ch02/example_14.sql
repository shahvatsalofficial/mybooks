SET LOCAL lock_timeout = '2000ms';
ALTER TABLE ledger_entries
    ADD COLUMN amount_cents BIGINT,
    ADD COLUMN currency CHAR(3);
