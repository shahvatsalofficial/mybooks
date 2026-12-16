def purge_older_than(conn: sqlite3.Connection, days: int) -> int:
    modifier = f"-{int(days)} days"
    with conn:
        cur = conn.execute(
            "DELETE FROM price_history WHERE recorded_at < datetime('now', ?)",
            (modifier,),
        )
        return cur.rowcount
