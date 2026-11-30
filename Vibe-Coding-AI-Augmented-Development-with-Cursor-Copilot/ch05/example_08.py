import hashlib, sqlite3
def validate_task(data: dict) -> list[str]:
    errs = [f"missing:{k}" for k in ("title", "cents") if k not in data]
    if "title" in data and not isinstance(data["title"], str):
        errs.append("type:title")
    if "cents" in data and (not isinstance(data["cents"], int) or isinstance(data["cents"], bool) or data["cents"] < 0):
        errs.append("value:cents")
    return errs
def insert_task(conn: sqlite3.Connection, payload: dict) -> tuple[bool, list[str]]:
    if errs := validate_task(payload):
        return False, errs
    tid = hashlib.sha256(payload["title"].encode("utf-8")).hexdigest()[:12]
    conn.execute("INSERT OR IGNORE INTO tasks VALUES (?, ?, ?)", (tid, payload["title"], payload["cents"]))
    return True, []
