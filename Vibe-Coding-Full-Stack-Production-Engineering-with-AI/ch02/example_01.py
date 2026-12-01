import re

UNSAFE_DDL = [
    (r"\bDROP\s+COLUMN\b", "LOCK_ERR: direct DROP COLUMN breaks rolling deploys"),
    (r"\bRENAME\s+COLUMN\b", "LOCK_ERR: in-place RENAME COLUMN breaks running containers"),
    (r"\bCREATE\s+(?:UNIQUE\s+)?INDEX\s+(?!CONCURRENTLY\b)", "LOCK_ERR: CREATE INDEX without CONCURRENTLY"),
    (r"\bADD\s+COLUMN\b.*\bNOT\s+NULL\b(?!.*\bDEFAULT\b)", "LOCK_ERR: bare NOT NULL blocks table"),
]

def audit_migration_sql(sql_text: str) -> list[str]:
    findings = [] if "lock_timeout" in sql_text.lower() else ["GUARD_ERR: missing lock_timeout guard"]
    for pattern, message in UNSAFE_DDL:
        if re.search(pattern, sql_text, re.IGNORECASE):
            findings.append(message)
    return findings
