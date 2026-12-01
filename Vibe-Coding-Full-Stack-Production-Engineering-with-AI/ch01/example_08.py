mapping = {
    "orders": ["orders", "order_items", "outbox_events"],
    "billing": ["invoices", "order_items"],
}
for issue in check_table_ownership(mapping):
    print(issue)
