# json_types_demo.py — Serializing dates and UTF-8 text cleanly
import json
from datetime import date

record = {
    "date": date.today().isoformat(),
    "topic": "Café Python Notes",
    "tags": ["utf8", "json"],
}
serialized = json.dumps(record, indent=2, ensure_ascii=False)
print(serialized)
