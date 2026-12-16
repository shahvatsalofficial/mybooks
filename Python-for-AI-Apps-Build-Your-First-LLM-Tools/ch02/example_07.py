from pydantic import BaseModel, field_validator

class TaggedTicket(BaseModel):
    tags: list[str]

    @field_validator("tags")
    @classmethod
    def normalize_tags(cls, values: list[str]) -> list[str]:
        seen: set[str] = set()
        result: list[str] = []
        for item in values:
            clean = item.strip().lower()
            if clean and clean not in seen:
                seen.add(clean)
                result.append(clean)
        if not 1 <= len(result) <= 4:
            raise ValueError("tags must contain 1 to 4 unique items")
        return result

print(TaggedTicket(tags=["Billing", "billing", "Refund"]).tags)
