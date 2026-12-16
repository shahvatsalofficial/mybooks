from __future__ import annotations
from enum import Enum
from typing import Annotated
from pydantic import BaseModel, ConfigDict, Field, field_validator, model_validator

class TicketCategory(str, Enum):
    BILLING = "billing"
    AUTH = "auth"
    BUG = "bug"
    FEATURE = "feature"

class PriorityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class TicketTriage(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)

    category: TicketCategory
    priority: PriorityLevel
    summary: Annotated[str, Field(min_length=10, max_length=180)]
    order_id: Annotated[str | None, Field(default=None, pattern=r"^ORD-\d{4,8}$")]
    requires_human: bool = False
    confidence: Annotated[float, Field(ge=0.0, le=1.0)]

    @field_validator("summary")
    @classmethod
    def no_newlines_in_summary(cls, value: str) -> str:
        return " ".join(value.split())

    @model_validator(mode="after")
    def critical_always_escalates(self) -> TicketTriage:
        if self.priority == PriorityLevel.CRITICAL and not self.requires_human:
            raise ValueError("Critical priority tickets must set requires_human=True")
        return self
