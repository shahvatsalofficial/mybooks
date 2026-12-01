unsafe_sql = """
ALTER TABLE accounts RENAME COLUMN acct_status TO status;
CREATE INDEX idx_accounts_email ON accounts (email);
"""
for err in audit_migration_sql(unsafe_sql):
    print(err)
