# Before (vulnerable AI-generated fallback):
def is_duplicate_unsafe(store, event_id: str) -> bool:
    try: return store.exists(event_id)
    except Exception: return False

# After (fail-closed explicit propagation):
class IdempotencyStoreError(RuntimeError): pass

def is_duplicate_safe(store, event_id: str) -> bool:
    try: return store.exists(event_id)
    except TimeoutError as exc:
        raise IdempotencyStoreError(f"Lookup timed out: {event_id}") from exc
