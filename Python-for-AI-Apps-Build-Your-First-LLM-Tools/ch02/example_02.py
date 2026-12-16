import json
from schemas import TicketTriage

schema = TicketTriage.model_json_schema()
print("Schema keys:", list(schema["properties"].keys()))

valid_payload = json.dumps({
    "category": "billing",
    "priority": "critical",
    "summary": "  Customer charged twice\n on invoice ORD-90421.  ",
    "order_id": "ORD-90421",
    "requires_human": True,
    "confidence": 0.94,
})
ticket = TicketTriage.model_validate_json(valid_payload)
print("Validated:", ticket.model_dump())
