class InMemoryOutboxBus:
    def __init__(self) -> None:
        self.processed_ids: set[str] = set()
        self.invoices: list[dict] = []

    def handle_order_confirmed(self, event: dict) -> str:
        ev_id = event["event_id"]
        if ev_id in self.processed_ids:
            return "SKIPPED_DUPLICATE"
        self.processed_ids.add(ev_id)
        self.invoices.append({"order_id": event["order_id"], "cents": event["total_cents"]})
        return "INVOICE_CREATED"
