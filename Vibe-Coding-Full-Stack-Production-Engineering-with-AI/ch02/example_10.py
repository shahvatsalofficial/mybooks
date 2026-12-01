def detect_schema_drift(orm_models: dict[str, set[str]], db_schema: dict[str, set[str]]) -> list[str]:
    drift: list[str] = []
    for table in sorted(set(orm_models) | set(db_schema)):
        model_cols = orm_models.get(table, set())
        db_cols = db_schema.get(table, set())
        for col in sorted(model_cols - db_cols):
            drift.append(f"DRIFT_ERR: {table}.{col} in ORM but missing in DB")
        for col in sorted(db_cols - model_cols):
            drift.append(f"DRIFT_ERR: {table}.{col} in DB but missing in ORM")
    return drift
