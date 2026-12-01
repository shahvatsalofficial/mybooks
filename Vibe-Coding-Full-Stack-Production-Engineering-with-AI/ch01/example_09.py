import hashlib
import json
import uuid
from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class OutboxEvent:
    event_id: str
    aggregate_type: str
    aggregate_id: str
    event_type: str
    payload_json: str
    idempotency_hash: str
