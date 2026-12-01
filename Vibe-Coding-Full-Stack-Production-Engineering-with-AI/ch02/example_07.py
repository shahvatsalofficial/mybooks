import sqlite3

def backfill_in_batches(conn: sqlite3.Connection, batch_size: int = 2) -> int:
    last_id, total_updated = 0, 0
    while True:
        rows = conn.execute(
            "SELECT id, old_status FROM accounts WHERE id > ? AND new_status IS NULL ORDER BY id LIMIT ?",
            (last_id, batch_size),
        ).fetchall()
        if not rows:
            return total_updated
        conn.executemany("UPDATE accounts SET new_status = ? WHERE id = ?", [(s, i) for i, s in rows])
        conn.commit()
        last_id, total_updated = rows[-1][0], total_updated + len(rows)
