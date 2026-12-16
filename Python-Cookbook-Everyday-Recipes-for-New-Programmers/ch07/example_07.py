from datetime import datetime, timezone
from pathlib import Path
import sqlite3


class SQLitePriceRepo:
    def __init__(self, db_path: Path) -> None:
        self.conn = connect_sqlite(db_path)
        init_schema(self.conn)

    def record_many(self, items: list[dict]) -> int:
        now = datetime.now(timezone.utc).isoformat()
        rows = [(item["sku"], float(item["current_price"]), now) for item in items]
        with self.conn:
            self.conn.executemany(
                "INSERT INTO price_history (sku, price, recorded_at) VALUES (?, ?, ?)",
                rows,
            )
        return len(rows)

    def stats_for_sku(self, sku: str) -> dict[str, float | int]:
        row = self.conn.execute(
            """
            SELECT COUNT(*) AS checks, MIN(price) AS low, MAX(price) AS high
            FROM price_history WHERE sku = ?
            """,
            (sku,),
        ).fetchone()
        return {"checks": int(row["checks"]), "low": float(row["low"]), "high": float(row["high"])}

    def close(self) -> None:
        self.conn.close()


if __name__ == "__main__":
    db_file = Path("./pricewatch_data/history.db")
    db_file.unlink(missing_ok=True)
    repo = SQLitePriceRepo(db_file)
    repo.record_many([{"sku": "MECH-KB", "current_price": 89.0}])
    repo.record_many([{"sku": "MECH-KB", "current_price": 79.0}])
    print("MECH-KB history:", repo.stats_for_sku("MECH-KB"))
    repo.close()
