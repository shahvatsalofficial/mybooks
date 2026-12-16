from __future__ import annotations
import json
from dataclasses import dataclass
from pydantic import ValidationError
from schemas import TicketTriage

@dataclass(frozen=True)
class QuarantineRecord:
    ticket_id: str
    raw_output: str
    error: str

def process_batch(raw_items: list[tuple[str, str]]) -> tuple[list[TicketTriage], list[QuarantineRecord]]:
    accepted: list[TicketTriage] = []
    quarantined: list[QuarantineRecord] = []

    for ticket_id, raw_json in raw_items:
        try:
            accepted.append(TicketTriage.model_validate_json(raw_json))
        except ValidationError as exc:
            quarantined.append(QuarantineRecord(
                ticket_id=ticket_id,
                raw_output=raw_json,
                error=exc.errors()[0]["msg"],
            ))
    return accepted, quarantined

if __name__ == "__main__":
    batch = [
        ("T-1", '{"category":"billing","priority":"high","summary":"Double charge on ORD-4412","order_id":"ORD-4412","requires_human":true,"confidence":0.92}'),
        ("T-2", '{"category":"billing","priority":"critical","summary":"Outage on billing portal","order_id":null,"requires_human":false,"confidence":0.88}'),
        ("T-3", '{"category":"bug","priority":"medium","summary":"CSV export fails on Safari","order_id":null,"requires_human":false,"confidence":0.81}'),
    ]
    ok, bad = process_batch(batch)
    print(f"Accepted: {len(ok)} | Quarantined: {len(bad)}")
    for item in bad:
        print(f"  Quarantined {item.ticket_id}: {item.error}")
