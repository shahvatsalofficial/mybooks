bus = InMemoryOutboxBus()
payload = {"event_id": "evt-001", "order_id": "ord-42", "total_cents": 12500}
print(bus.handle_order_confirmed(payload))
print(bus.handle_order_confirmed(payload))
print(f"Total invoices: {len(bus.invoices)}")
