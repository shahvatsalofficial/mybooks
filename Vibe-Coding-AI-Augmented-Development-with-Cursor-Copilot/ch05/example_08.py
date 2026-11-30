import sqlite3
from contextlib import contextmanager

@contextmanager
def rollback_tx(conn: sqlite3.Connection):
    conn.execute("SAVEPOINT slice_test")
    try: yield conn
    finally: conn.execute("ROLLBACK TO SAVEPOINT slice_test")

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, cents INTEGER CHECK(cents >= 0))")
with rollback_tx(db):
    db.execute("INSERT INTO tasks VALUES ('t1', 900)")
    print("inside_tx:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
print("after_rollback:", db.execute("SELECT COUNT(*) FROM tasks").fetchone()[0])
