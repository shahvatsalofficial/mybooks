orm = {"invoices": {"id", "order_id", "tax_cents"}}
db = {"invoices": {"id", "order_id", "legacy_tax"}}
for line in detect_schema_drift(orm, db):
    print(line)
