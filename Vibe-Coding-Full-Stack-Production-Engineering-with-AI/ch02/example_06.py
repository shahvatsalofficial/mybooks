def build_safe_not_null_sql(table: str, column: str, lock_ms: int = 2000) -> str:
    cname = f"chk_{table}_{column}_not_null"
    return "\n".join([
        f"SET LOCAL lock_timeout = '{lock_ms}ms';",
        f"ALTER TABLE {table} ADD CONSTRAINT {cname}",
        f"    CHECK ({column} IS NOT NULL) NOT VALID;",
        f"-- Run in a separate transaction after backfill:",
        f"ALTER TABLE {table} VALIDATE CONSTRAINT {cname};",
    ])

print(build_safe_not_null_sql("accounts", "billing_tier"))
