import hashlib, json

class IdempotencyGate:
    def __init__(self) -> None:
        self._store: dict[str, tuple[str, int, dict[str, object]]] = {}
    def execute(self, key: str, body: dict[str, object], fn) -> tuple[int, dict[str, object]]:
        digest = hashlib.sha256(json.dumps(body, sort_keys=True).encode()).hexdigest()
        if key in self._store:
            saved_hash, status, resp = self._store[key]
            if saved_hash != digest:
                return 422, {"type": "urn:err:conflict", "title": "Mismatch", "status": 422, "detail": "Body mismatch."}
            return status, resp
        status, resp = fn(body)
        self._store[key] = (digest, status, resp)
        return status, resp
