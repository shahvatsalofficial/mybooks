db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE accounts (id INT PRIMARY KEY, old_status TEXT, new_status TEXT)")
db.executemany("INSERT INTO accounts VALUES (?, ?, NULL)", [(1, "active"), (2, "trial"), (3, "active")])
print(f"Backfilled rows: {backfill_in_batches(db, batch_size=2)}")
