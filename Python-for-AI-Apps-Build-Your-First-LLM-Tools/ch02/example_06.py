from __future__ import annotations
from pydantic import BaseModel, ConfigDict

class TicketTriageV1(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: str
    priority: str

class TicketTriageV2(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: str
    priority: str
    schema_version: int = 2
    product_area: str = "core"

if __name__ == "__main__":
    old_json = TicketTriageV1(category="auth", priority="critical").model_dump_json()
    upgraded = TicketTriageV2.model_validate_json(old_json)
    print("Upgraded V1->V2:", upgraded.model_dump())
