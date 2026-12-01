import sqlite3
from contextlib import contextmanager
from typing import Iterator
@contextmanager
def isolated_savepoint(conn: sqlite3.Connection, name: str = "sp_test") -> Iterator[sqlite3.Connection]:
    conn.execute(f"SAVEPOINT {name}")
    try: yield conn
    finally:
        conn.execute(f"ROLLBACK TO SAVEPOINT {name}")
        conn.execute(f"RELEASE SAVEPOINT {name}")
def run_isolated_insert_check() -> int:
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE orders (id INTEGER PRIMARY KEY, total_cents INTEGER NOT NULL)")
    with isolated_savepoint(db): db.execute("INSERT INTO orders (id, total_cents) VALUES (1, 4900)")
    return db.execute("SELECT COUNT(*) FROM orders").fetchone()[0]
