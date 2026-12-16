import sqlite3


def explain_plan(conn: sqlite3.Connection, sql: str, params: tuple) -> list[str]:
    rows = conn.execute(f"EXPLAIN QUERY PLAN {sql}", params).fetchall()
    return [row[-1] for row in rows]


if __name__ == "__main__":
    mem = sqlite3.connect(":memory:")
    mem.execute("CREATE TABLE prices (id INTEGER PRIMARY KEY, sku TEXT, price REAL)")
    print("Without index:", explain_plan(mem, "SELECT * FROM prices WHERE sku = ?", ("MECH-KB",)))
    mem.execute("CREATE INDEX idx_prices_sku ON prices(sku)")
    print("With index:   ", explain_plan(mem, "SELECT * FROM prices WHERE sku = ?", ("MECH-KB",)))
    mem.close()
