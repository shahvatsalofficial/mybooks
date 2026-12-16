import os
import time
from dataclasses import dataclass

@dataclass(frozen=True)
class QuickReply:
    provider: str
    model: str
    text: str
    prompt_tokens: int
    completion_tokens: int
    latency_ms: float

def ask_llm(prompt: str) -> QuickReply:
    start = time.perf_counter()
    if os.getenv("SUPPORTPULSE_MOCK", "1") == "1":
        reply_text = (
            "Category: Billing | Priority: High | "
            "Summary: Duplicate charge on invoice #4821."
        )
        elapsed = round((time.perf_counter() - start) * 1000, 2)
        return QuickReply("mock-openai", "gpt-4o-mini", reply_text, 28, 16, elapsed)

    from openai import OpenAI
    client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2,
    )
    elapsed = round((time.perf_counter() - start) * 1000, 2)
    usage = resp.usage
    return QuickReply(
        provider="openai",
        model="gpt-4o-mini",
        text=resp.choices[0].message.content or "",
        prompt_tokens=usage.prompt_tokens if usage else 0,
        completion_tokens=usage.completion_tokens if usage else 0,
        latency_ms=elapsed,
    )

if __name__ == "__main__":
    ticket = "Customer says: I was billed twice for Pro plan on May 3."
    res = ask_llm(f"Classify this support ticket: {ticket}")
    print(f"[{res.provider}:{res.model}] {res.text}")
    print(f"Tokens: in={res.prompt_tokens}, out={res.completion_tokens}, latency={res.latency_ms}ms")
