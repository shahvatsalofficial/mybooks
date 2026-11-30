import hashlib, sqlite3

def det_id(key: str) -> str:
    return hashlib.sha256(key.encode("utf-8")).hexdigest()[:12]

conn = sqlite3.connect(":memory:")
conn.execute("CREATE TABLE tasks (id TEXT PRIMARY KEY, title TEXT NOT NULL, cents INTEGER CHECK(cents >= 0))")
seeds = [("alpha-api", "Build OpenAPI contract", 15000), ("beta-ui", "Wire typed client", 22000)]
for slug, title, cents in seeds:
    conn.execute("INSERT OR IGNORE INTO tasks VALUES (?, ?, ?)", (det_id(slug), title, cents))
conn.commit()
rows = conn.execute("SELECT id, title, cents FROM tasks ORDER BY id").fetchall()
for row in rows:
    print(row)
