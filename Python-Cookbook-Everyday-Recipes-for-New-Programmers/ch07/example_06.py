import csv
from pathlib import Path
import sqlite3


def export_query_to_csv(conn: sqlite3.Connection, sku: str, out_csv: Path) -> int:
    cursor = conn.execute(
        "SELECT sku, price, recorded_at FROM price_history WHERE sku = ? ORDER BY recorded_at",
        (sku,),
    )
    headers = [desc[0] for desc in cursor.description]
    count = 0
    with out_csv.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(headers)
        for row in cursor:
            writer.writerow(list(row))
            count += 1
    return count


if __name__ == "__main__":
    mem = sqlite3.connect(":memory:")
    mem.execute("CREATE TABLE price_history (sku TEXT, price REAL, recorded_at TEXT)")
    mem.execute("INSERT INTO price_history VALUES ('MECH-KB', 82.5, '2027-01-15T10:00:00Z')")
    dest = Path("./sandbox_sql_export.csv")
    print("Exported rows:", export_query_to_csv(mem, "MECH-KB", dest))
    mem.close()
