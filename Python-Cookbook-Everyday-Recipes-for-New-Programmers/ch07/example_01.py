from pathlib import Path
import sqlite3


def connect_sqlite(db_path: Path) -> sqlite3.Connection:
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path, timeout=10.0)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    conn.execute("PRAGMA journal_mode = WAL;")
    return conn


def init_schema(conn: sqlite3.Connection) -> None:
    with conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS price_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                sku TEXT NOT NULL,
                price REAL NOT NULL,
                recorded_at TEXT NOT NULL
            )
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_price_sku_time ON price_history(sku, recorded_at)"
        )


if __name__ == "__main__":
    db = Path("./sandbox_prices.db")
    db.unlink(missing_ok=True)
    with connect_sqlite(db) as conn:
        init_schema(conn)
        with conn:
            conn.execute(
                "INSERT INTO price_history (sku, price, recorded_at) VALUES (?, ?, ?)",
                ("MECH-KB", 79.00, "2027-01-15T10:00:00Z"),
            )
        row = conn.execute("SELECT sku, price FROM price_history WHERE sku = ?", ("MECH-KB",)).fetchone()
        print(f"Row: sku={row['sku']}, price={row['price']:.2f}")
