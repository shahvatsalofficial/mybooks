import sqlite3

MIGRATIONS: list[tuple[int, list[str]]] = [
    (
        1,
        [
            "CREATE TABLE price_history (id INTEGER PRIMARY KEY, sku TEXT NOT NULL, price REAL NOT NULL)",
        ],
    ),
    (
        2,
        [
            "ALTER TABLE price_history ADD COLUMN currency TEXT NOT NULL DEFAULT 'USD'",
        ],
    ),
]


def apply_migrations(conn: sqlite3.Connection) -> int:
    current = conn.execute("PRAGMA user_version").fetchone()[0]
    for version, statements in MIGRATIONS:
        if current < version:
            with conn:
                for sql in statements:
                    conn.execute(sql)
                conn.execute(f"PRAGMA user_version = {version}")
            current = version
    return current


if __name__ == "__main__":
    mem = sqlite3.connect(":memory:")
    print("Migrated to version:", apply_migrations(mem))
    print("Re-run idempotent version:", apply_migrations(mem))
    mem.close()
