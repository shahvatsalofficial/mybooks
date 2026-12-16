from pydantic import BaseModel
from schemas import TicketTriage

def to_openai_strict_schema(model_cls: type[BaseModel]) -> dict:
    schema = model_cls.model_json_schema()
    schema["additionalProperties"] = False
    schema["required"] = list(schema.get("properties", {}).keys())
    return schema

strict = to_openai_strict_schema(TicketTriage)
print("additionalProperties:", strict["additionalProperties"], "required count:", len(strict["required"]))
