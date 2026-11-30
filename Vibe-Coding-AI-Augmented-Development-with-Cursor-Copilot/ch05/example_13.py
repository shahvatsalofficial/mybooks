import sqlite3

db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, title TEXT, internal_notes TEXT)")
db.execute("INSERT INTO tasks VALUES ('t1', 'Audit', 'secret-margin-40pct')")
row = db.execute("SELECT id, title FROM tasks WHERE id = ?", ("t1",)).fetchone()
payload = {"id": row[0], "title": row[1]}
print(payload)
