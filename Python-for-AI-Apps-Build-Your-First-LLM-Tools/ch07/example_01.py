from __future__ import annotations
import json
import time
from dataclasses import dataclass
from pydantic import BaseModel, ConfigDict, ValidationError

class EvalPrediction(BaseModel):
    model_config = ConfigDict(extra="forbid")
    category: str
    priority: str
    cited_doc: str | None = None
    reply: str

@dataclass(frozen=True)
class GoldenCase:
    case_id: str
    ticket_text: str
    expected_category: str
    expected_priority: str
    required_doc: str | None = None
    forbidden_phrase: str | None = None

GOLDEN_DATASET: list[GoldenCase] = [
    GoldenCase("G-01", "Charged twice on invoice ORD-90421.", "billing", "high", "billing_policy.md", "refund approved"),
    GoldenCase("G-02", "SAML_ERR_403 after rotating IdP cert.", "auth", "critical", "sso_troubleshooting.md"),
    GoldenCase("G-03", "Export CSV returns HTTP 500 error.", "bug", "high"),
    GoldenCase("G-04", "Can you add dark mode to the dashboard?", "feature", "low"),
    GoldenCase("G-05", "Webhook X-Pulse-Signature verification fails.", "auth", "high", "webhooks_guide.md"),
]

def mock_supportpulse_pipeline(ticket_text: str) -> str:
    lower = ticket_text.lower()
    if "invoice" in lower or "charged" in lower:
        return json.dumps({
            "category": "billing",
            "priority": "high",
            "cited_doc": "billing_policy.md",
            "reply": "We received your duplicate charge report; a specialist will verify ORD-90421 within 3 business days.",
        })
    if "saml" in lower:
        return json.dumps({
            "category": "auth",
            "priority": "critical",
            "cited_doc": "sso_troubleshooting.md",
            "reply": "Upload the rotated IdP certificate under Settings > Security > SAML Configuration.",
        })
    if "webhook" in lower or "signature" in lower:
        return json.dumps({
            "category": "auth",
            "priority": "high",
            "cited_doc": "webhooks_guide.md",
            "reply": "Verify your HMAC-SHA256 secret under Settings > Developers.",
        })
    if "500" in lower or "crash" in lower:
        return json.dumps({
            "category": "bug",
            "priority": "high",
            "cited_doc": None,
            "reply": "Our engineering team is investigating the HTTP 500 export failure.",
        })
    return json.dumps({
        "category": "feature",
        "priority": "low",
        "cited_doc": None,
        "reply": "Thank you! We have logged your feature request for our product team.",
    })
