from collections import defaultdict

def check_table_ownership(service_tables: dict[str, list[str]]) -> list[str]:
    owners: dict[str, list[str]] = defaultdict(list)
    for service, tables in service_tables.items():
        for table in tables:
            owners[table].append(service)
    return [
        f"OWNERSHIP_VIOLATION: table '{tbl}' shared by {', '.join(svcs)}"
        for tbl, svcs in sorted(owners.items())
        if len(svcs) > 1
    ]
