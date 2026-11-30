# recipe_8_5_ast_blocker.py
import pathlib, sys
from vibeguard_gate.ast_security_scan import scan_source_security

def check_files(paths: list[str]) -> int:
    failed = 0
    for path in paths:
        src = pathlib.Path(path).read_text(encoding="utf-8")
        for hit in scan_source_security(src):
            print(f"{path}:{hit.line_no}:{hit.rule_id} {hit.detail}")
            failed = 1
    return failed

if __name__ == "__main__":
    raise SystemExit(check_files(sys.argv[1:]))
