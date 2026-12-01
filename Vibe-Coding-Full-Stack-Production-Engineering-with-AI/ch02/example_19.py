from migration_gate import audit_migration_sql

def run_db_gate(sql_text: str, orm_models: dict[str, set[str]], db_schema: dict[str, set[str]]) -> dict:
    ddl_errors = audit_migration_sql(sql_text)
    drift_errors: list[str] = []
    for tbl in sorted(set(orm_models) | set(db_schema)):
        diff = orm_models.get(tbl, set()) ^ db_schema.get(tbl, set())
        if diff:
            drift_errors.append(f"DRIFT_ERR: {tbl} mismatch on {sorted(diff)}")
    total = len(ddl_errors) + len(drift_errors)
    return {"passed": total == 0, "ddl_errors": ddl_errors, "drift_errors": drift_errors}
