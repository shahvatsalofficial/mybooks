# guard_contract_tests.py
def block_contract_test_edits(diff_headers: list[str]) -> list[str]:
    protected = ("tests/contracts/", "tests/security/")
    return [
        f"Blocked: agent attempted to modify protected test {path}"
        for path in diff_headers
        if path.startswith(protected)
    ]

print(block_contract_test_edits(["src/exporter.py", "tests/contracts/test_csv_headers.py"]))
