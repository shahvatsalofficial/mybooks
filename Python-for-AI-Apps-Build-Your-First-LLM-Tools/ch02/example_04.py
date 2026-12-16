from __future__ import annotations
from typing import Annotated, Literal
from pydantic import BaseModel, ConfigDict, Field

class BillingAction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    kind: Literal["billing"]
    invoice_id: str = Field(pattern=r"^ORD-\d{4,8}$")
    refund_requested: bool

class AuthAction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    kind: Literal["auth"]
    idp_provider: Literal["okta", "azure_ad", "google", "other"]
    error_code: str = Field(min_length=3, max_length=32)

class BugAction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    kind: Literal["bug"]
    endpoint_path: str = Field(pattern=r"^/[a-zA-Z0-9_/-]*$")
    http_status: int = Field(ge=400, le=599)

ActionUnion = Annotated[BillingAction | AuthAction | BugAction, Field(discriminator="kind")]

class EnrichedTicket(BaseModel):
    model_config = ConfigDict(extra="forbid")
    ticket_id: str
    action: ActionUnion

if __name__ == "__main__":
    sample = '{"ticket_id": "T-101", "action": {"kind": "auth", "idp_provider": "okta", "error_code": "SAML_ERR_403"}}'
    parsed = EnrichedTicket.model_validate_json(sample)
    print(type(parsed.action).__name__, "->", parsed.action)
