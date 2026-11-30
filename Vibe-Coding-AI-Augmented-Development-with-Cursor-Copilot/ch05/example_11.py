import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, status TEXT, cents INTEGER)")
cnt, total = db.execute("SELECT COUNT(*), SUM(cents) FROM tasks WHERE status='paid'").fetchone()
print({"row_count": cnt, "total_cents": total})
