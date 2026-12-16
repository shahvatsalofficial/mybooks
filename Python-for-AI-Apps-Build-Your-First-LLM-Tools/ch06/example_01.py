from __future__ import annotations
import json
from dataclasses import dataclass
from typing import Any, Callable
from pydantic import BaseModel, ConfigDict, Field, ValidationError

class LookupOrderArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(pattern=r"^ORD-\d{4,8}$")

class CreateEscalationArgs(BaseModel):
    model_config = ConfigDict(extra="forbid")
    order_id: str = Field(pattern=r"^ORD-\d{4,8}$")
    reason: str = Field(min_length=5, max_length=200)

ORDERS_DB: dict[str, dict[str, str]] = {
    "ORD-90421": {"status": "duplicate_charge_detected", "amount_usd": "49.00", "plan": "Pro"},
    "ORD-10240": {"status": "paid", "amount_usd": "19.00", "plan": "Starter"},
}

def lookup_order(args: LookupOrderArgs) -> dict[str, Any]:
    record = ORDERS_DB.get(args.order_id)
    if not record:
        return {"found": False, "order_id": args.order_id}
    return {"found": True, "order_id": args.order_id, **record}

def create_escalation(args: CreateEscalationArgs) -> dict[str, Any]:
    return {
        "escalated": True,
        "ticket_ref": f"ESC-{args.order_id}",
        "reason": args.reason,
    }

@dataclass(frozen=True)
class ToolSpec:
    name: str
    description: str
    args_model: type[BaseModel]
    handler: Callable[[Any], dict[str, Any]]

    def openai_schema(self) -> dict[str, Any]:
        return {
            "type": "function",
            "function": {
                "name": self.name,
                "description": self.description,
                "parameters": self.args_model.model_json_schema(),
            },
        }

class ToolRegistry:
    def __init__(self, specs: list[ToolSpec]) -> None:
        self._tools: dict[str, ToolSpec] = {spec.name: spec for spec in specs}

    def schemas(self) -> list[dict[str, Any]]:
        return [spec.openai_schema() for spec in self._tools.values()]

    def dispatch(self, name: str, raw_args_json: str) -> str:
        spec = self._tools.get(name)
        if spec is None:
            return json.dumps({"error": f"Tool '{name}' is not in the allowlist."})
        try:
            parsed_args = spec.args_model.model_validate_json(raw_args_json)
        except ValidationError as exc:
            return json.dumps({"error": "Invalid arguments", "details": str(exc)})
        result = spec.handler(parsed_args)
        return json.dumps(result)
