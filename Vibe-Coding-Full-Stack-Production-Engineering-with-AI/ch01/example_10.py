def build_outbox_event(agg_type: str, agg_id: str, ev_type: str, payload: dict) -> OutboxEvent:
    canonical = json.dumps(payload, sort_keys=True, separators=(",", ":"))
    digest = hashlib.sha256(f"{agg_type}:{agg_id}:{ev_type}:{canonical}".encode()).hexdigest()
    return OutboxEvent(
        event_id=str(uuid.uuid5(uuid.NAMESPACE_URL, digest)),
        aggregate_type=agg_type,
        aggregate_id=agg_id,
        event_type=ev_type,
        payload_json=canonical,
        idempotency_hash=digest[:16],
    )
