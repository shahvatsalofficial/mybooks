import sqlite3

def assert_uses_index(conn: sqlite3.Connection, sql: str, params: tuple = ()) -> list[str]:
    plan_rows = conn.execute(f"EXPLAIN QUERY PLAN {sql}", params).fetchall()
    warnings: list[str] = []
    for row in plan_rows:
        detail = row[-1]
        if "SCAN " in detail and "USING INDEX" not in detail and "USING COVERING INDEX" not in detail:
            warnings.append(f"FULL_SCAN_ERR: {detail}")
    return warnings
