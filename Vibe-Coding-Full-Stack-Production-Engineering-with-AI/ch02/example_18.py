import re

def audit_no_select_star(sql_text: str) -> list[str]:
    findings: list[str] = []
    if re.search(r"\bSELECT\s+\*", sql_text, re.IGNORECASE):
        findings.append("STYLE_ERR: avoid SELECT * in migrations")
    if re.search(r"\bUPDATE\s+\w+\s+SET\b(?!.*\bWHERE\b)", sql_text, re.IGNORECASE | re.DOTALL):
        findings.append("SAFETY_ERR: unbounded UPDATE without WHERE clause")
    return findings

print(audit_no_select_star("INSERT INTO archive SELECT * FROM orders;"))
