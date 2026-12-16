import sqlite3


def upsert_target_price(conn: sqlite3.Connection, sku: str, target_price: float) -> None:
    with conn:
        conn.execute(
            """
            INSERT INTO targets (sku, target_price)
            VALUES (?, ?)
            ON CONFLICT(sku) DO UPDATE SET target_price = excluded.target_price
            """,
            (sku, target_price),
        )
