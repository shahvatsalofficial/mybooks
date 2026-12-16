import json
import re
import sys
from collections import Counter
from pathlib import Path

SECRET_RE = re.compile(r"(Bearer\s+[A-Za-z0-9._-]+|whsec_[A-Za-z0-9]+)")


def redact(text: str) -> str:
    return SECRET_RE.sub("[REDACTED_SECRET]", text)


def build_bundle(log_path: Path, target_trace: str | None = None) -> str:
    errors: Counter[str] = Counter()
    trace_lines: list[str] = []

    for raw in log_path.read_text(encoding="utf-8").splitlines():
        line = redact(raw)
        try:
            entry = json.loads(line)
        except json.JSONDecodeError:
            continue
        if target_trace and entry.get("trace_id") == target_trace:
            trace_lines.append(f"[{entry.get('ts')}] {entry.get('level')} {entry.get('msg')}")
        if entry.get("level") in ("ERROR", "CRITICAL"):
            errors[entry.get("msg", "unknown")] += 1

    out = ["## Top Errors", *[f"- ({cnt}x) {msg}" for msg, cnt in errors.most_common(10)]]
    if trace_lines:
        out.extend(["\n## Trace Timeline", *trace_lines])
    return "\n".join(out)


if __name__ == "__main__":
    print(build_bundle(Path(sys.argv[1]), sys.argv[2] if len(sys.argv) > 2 else None))
