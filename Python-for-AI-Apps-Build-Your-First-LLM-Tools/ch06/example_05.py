from __future__ import annotations
from tool_registry import LookupOrderArgs, ToolSpec, lookup_order

def to_anthropic_tool(spec: ToolSpec) -> dict[str, object]:
    return {
        "name": spec.name,
        "description": spec.description,
        "input_schema": spec.args_model.model_json_schema(),
    }

if __name__ == "__main__":
    spec = ToolSpec("lookup_order", "Look up order status", LookupOrderArgs, lookup_order)
    print("OpenAI keys   :", list(spec.openai_schema()["function"].keys()))
    print("Anthropic keys:", list(to_anthropic_tool(spec).keys()))
