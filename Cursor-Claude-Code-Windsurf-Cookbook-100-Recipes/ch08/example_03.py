# services/lambda_worker/handler.py
import json
import logging
from typing import Any

logger = logging.getLogger("pulse.lambda.worker")
logger.setLevel(logging.INFO)


def process_single_event(payload: dict[str, Any]) -> None:
    if "tenant_id" not in payload or "event_id" not in payload:
        raise ValueError("Malformed webhook event: missing tenant_id or event_id")
    # Idempotent upsert into ledger store happens here
    logger.info("processed_webhook event_id=%s tenant=%s", payload["event_id"], payload["tenant_id"])


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, list[dict[str, str]]]:
    batch_item_failures: list[dict[str, str]] = []
    for record in event.get("Records", []):
        msg_id = record["messageId"]
        try:
            body = json.loads(record["body"])
            process_single_event(body)
        except Exception as exc:
            logger.error("record_failed message_id=%s err=%s", msg_id, exc)
            batch_item_failures.append({"itemIdentifier": msg_id})
    return {"batchItemFailures": batch_item_failures}
