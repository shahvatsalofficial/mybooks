import re, sqlite3
from collections import Counter

SELECT_RE = re.compile(r"\bFROM\s+([a-zA-Z_][a-zA-Z0-9_]*)", re.IGNORECASE)

def detect_n_plus_one(conn: sqlite3.Connection, fn, threshold: int = 2) -> list[str]:
    counts: Counter[str] = Counter()
    conn.set_trace_callback(
        lambda sql: counts.update(SELECT_RE.findall(sql)) if sql.lstrip().upper().startswith("SELECT") else None
    )
    try:
        fn(conn)
    finally:
        conn.set_trace_callback(None)
    return [f"N_PLUS_ONE: table '{t}' queried {n} times" for t, n in counts.items() if n > threshold]
