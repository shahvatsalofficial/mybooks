# recipe_03_ignore_audit.py
from fnmatch import fnmatch

def audit_unignored_bloat(paths: list[str], ignore_patterns: list[str]) -> list[str]:
    bloat_markers = ("dist/*", "build/*", "*_pb2.py", "*.min.js", "fixtures/*.json")
    flagged: list[str] = []
    for path in paths:
        is_bloat = any(fnmatch(path, m) for m in bloat_markers)
        is_ignored = any(fnmatch(path, pat) for pat in ignore_patterns)
        if is_bloat and not is_ignored:
            flagged.append(path)
    return flagged

files = ["src/app.py", "build/old_auth.py", "fixtures/big_dump.json", "dist/bundle.min.js"]
print("Unignored bloat:", audit_unignored_bloat(files, ["dist/*"]))
