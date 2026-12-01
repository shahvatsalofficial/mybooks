def upcast_order_confirmed(event: dict) -> dict:
    version = event.get("schema_version", 1)
    if version == 2:
        return event
    if version == 1:
        cents = round(float(event["amount_dollars"]) * 100)
        return {
            "schema_version": 2,
            "event_id": event["event_id"],
            "order_id": event["order_id"],
            "total_cents": cents,
            "currency": event.get("currency", "USD"),
        }
    raise ValueError(f"Unsupported schema_version: {version}")
