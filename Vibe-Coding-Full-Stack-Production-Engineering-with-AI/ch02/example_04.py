db = sqlite3.connect(":memory:")
db.executescript("CREATE TABLE users(id INT); CREATE TABLE orders(id INT, user_id INT);")
db.executemany("INSERT INTO users VALUES (?)", [(1,), (2,), (3,)])

def bad_loader(c: sqlite3.Connection) -> None:
    for (uid,) in c.execute("SELECT id FROM users").fetchall():
        c.execute("SELECT id FROM orders WHERE user_id = ?", (uid,)).fetchall()

print(detect_n_plus_one(db, bad_loader))
