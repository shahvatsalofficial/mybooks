import re
from pathlib import Path
BARREL_RE = re.compile(r"""import\s+.*?\s+from\s+['"](@/components|\.\.?/components)['"]""")
HEAVY_RE = re.compile(r"""import\s+.*?\s+from\s+['"](recharts|xlsx|monaco-editor)['"]""")

def audit_bundle_imports(root_dir: Path) -> list[str]:
    """Flag barrel imports and eager heavy vendor imports in TS/TSX files."""
    findings: list[str] = []
    for path in sorted(root_dir.rglob("*.ts*")):
        text = path.read_text(encoding="utf-8", errors="ignore")
        if BARREL_RE.search(text):
            findings.append(f"{path.name}: barrel import defeats tree-shaking")
        if HEAVY_RE.search(text) and "lazy(" not in text:
            findings.append(f"{path.name}: eager heavy vendor import")
    return findings
