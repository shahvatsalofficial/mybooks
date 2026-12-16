from __future__ import annotations
import json
from dataclasses import dataclass
from tool_registry import (
    CreateEscalationArgs,
    LookupOrderArgs,
    ToolRegistry,
    ToolSpec,
    create_escalation,
    lookup_order,
)

@dataclass(frozen=True)
class ToolCall:
    id: str
    name: str
    arguments_json: str

class MockToolLLM:
    """Deterministic multi-step mock simulating OpenAI/Anthropic tool_calls."""
    def next_step(self, messages: list[dict[str, str]]) -> dict[str, object]:
        tool_msgs = [m for m in messages if m["role"] == "tool"]
        if len(tool_msgs) == 0:
            return {
                "tool_calls": [
                    ToolCall("call_1", "lookup_order", '{"order_id": "ORD-90421"}')
                ]
            }
        if len(tool_msgs) == 1:
            data = json.loads(tool_msgs[0]["content"])
            if data.get("status") == "duplicate_charge_detected":
                return {
                    "tool_calls": [
                        ToolCall(
                            "call_2",
                            "create_escalation",
                            '{"order_id": "ORD-90421", "reason": "Duplicate charge USD 49.00"}',
                        )
                    ]
                }
        last = json.loads(tool_msgs[-1]["content"])
        return {
            "content": (
                f"Verified order ORD-90421. Escalation ticket {last.get('ticket_ref')} "
                "has been created for a billing specialist."
            )
        }

def run_tool_loop(
    llm: MockToolLLM,
    registry: ToolRegistry,
    user_query: str,
    max_steps: int = 4,
) -> str:
    messages: list[dict[str, str]] = [{"role": "user", "content": user_query}]
    for step in range(1, max_steps + 1):
        reply = llm.next_step(messages)
        calls = reply.get("tool_calls")
        if not calls:
            return str(reply.get("content", ""))
        for call in calls:
            assert isinstance(call, ToolCall)
            output_json = registry.dispatch(call.name, call.arguments_json)
            print(f"[step {step}] {call.name}({call.arguments_json}) -> {output_json}")
            messages.append({"role": "tool", "name": call.name, "content": output_json})
    raise RuntimeError(f"Tool loop exceeded max_steps={max_steps}")

if __name__ == "__main__":
    registry = ToolRegistry([
        ToolSpec("lookup_order", "Look up order status by ORD-ID", LookupOrderArgs, lookup_order),
        ToolSpec("create_escalation", "Escalate an order to billing", CreateEscalationArgs, create_escalation),
    ])
    final_answer = run_tool_loop(MockToolLLM(), registry, "Check order ORD-90421 for duplicate charge.")
    print("Final Answer:", final_answer)
    print("Blocked tool test:", registry.dispatch("drop_database", "{}"))
