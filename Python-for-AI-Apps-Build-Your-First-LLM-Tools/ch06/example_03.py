from __future__ import annotations
import json
from dataclasses import dataclass, field
from datetime import datetime, timezone

@dataclass(frozen=True)
class ExecutionContext:
    user_id: str
    tenant_id: str
    role: str  # "customer" | "support_agent"

@dataclass(frozen=True)
class AuditEvent:
    timestamp: str
    user_id: str
    tenant_id: str
    tool_name: str
    allowed: bool
    detail: str

ORDERS_BY_TENANT: dict[str, dict[str, str]] = {
    "ORD-90421": {"tenant_id": "acme-corp", "status": "duplicate_charge_detected"},
    "ORD-10240": {"tenant_id": "globex-inc", "status": "paid"},
}

def secure_lookup_order(ctx: ExecutionContext, order_id: str, audit_log: list[AuditEvent]) -> str:
    record = ORDERS_BY_TENANT.get(order_id)
    now = datetime.now(timezone.utc).isoformat()
    if not record:
        audit_log.append(AuditEvent(now, ctx.user_id, ctx.tenant_id, "lookup_order", True, f"not_found:{order_id}"))
        return json.dumps({"found": False, "order_id": order_id})

    if record["tenant_id"] != ctx.tenant_id and ctx.role != "support_agent":
        audit_log.append(AuditEvent(now, ctx.user_id, ctx.tenant_id, "lookup_order", False, f"cross_tenant_denied:{order_id}"))
        return json.dumps({"error": "Access denied for this order ID."})

    audit_log.append(AuditEvent(now, ctx.user_id, ctx.tenant_id, "lookup_order", True, f"ok:{order_id}"))
    return json.dumps({"found": True, "order_id": order_id, "status": record["status"]})

if __name__ == "__main__":
    audit: list[AuditEvent] = []
    acme_user = ExecutionContext(user_id="u-101", tenant_id="acme-corp", role="customer")
    print("Own order :", secure_lookup_order(acme_user, "ORD-90421", audit))
    print("Other org :", secure_lookup_order(acme_user, "ORD-10240", audit))
    for ev in audit:
        print(f"AUDIT allowed={ev.allowed} tenant={ev.tenant_id} detail={ev.detail}")
