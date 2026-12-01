ev = build_outbox_event("Order", "ord_901", "OrderConfirmed", {"total_cents": 4900, "currency": "USD"})
print(ev.event_id, ev.idempotency_hash)
