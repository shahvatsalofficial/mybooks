import sqlite3


def query_min_price(conn: sqlite3.Connection, sku: str) -> float | None:
    cursor = conn.execute(
        "SELECT MIN(price) AS min_price FROM price_history WHERE sku = ?",
        (sku,),
    )
    row = cursor.fetchone()
    return float(row["min_price"]) if row and row["min_price"] is not None else None


def insert_batch(conn: sqlite3.Connection, rows: list[tuple[str, float, str]]) -> int:
    with conn:
        conn.executemany(
            "INSERT INTO price_history (sku, price, recorded_at) VALUES (?, ?, ?)",
            rows,
        )
    return len(rows)


if __name__ == "__main__":
    conn = sqlite3.connect(":memory:")
    conn.row_factory = sqlite3.Row
    init_schema(conn)
    batch = [
        ("MECH-KB", 89.0, "2027-01-14T10:00:00Z"),
        ("MECH-KB", 79.0, "2027-01-15T10:00:00Z"),
        ("USB-HUB", 29.99, "2027-01-15T10:00:00Z"),
    ]
    print("Inserted:", insert_batch(conn, batch))
    print("Min MECH-KB:", query_min_price(conn, "MECH-KB"))
    print("Injection attempt:", query_min_price(conn, "'; DROP TABLE price_history; --"))
    conn.close()
