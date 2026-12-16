import os
import random
import time
from llm_gateway import LLMProvider, LLMRequest, LLMResponse
from providers import AnthropicProvider, GeminiProvider, MockProvider, OpenAIProvider

class TransientLLMError(RuntimeError):
    pass

def call_with_retry(
    provider: LLMProvider,
    req: LLMRequest,
    max_attempts: int = 3,
    base_delay_s: float = 0.25,
) -> LLMResponse:
    last_err: Exception | None = None
    for attempt in range(1, max_attempts + 1):
        try:
            return provider.complete(req)
        except (TransientLLMError, TimeoutError, ConnectionError) as exc:
            last_err = exc
            if attempt == max_attempts:
                break
            jitter = random.uniform(0.0, 0.1)
            time.sleep(base_delay_s * (2 ** (attempt - 1)) + jitter)
    raise RuntimeError(f"Provider {provider.name} failed after {max_attempts} attempts") from last_err

def get_provider(name: str) -> LLMProvider:
    if os.getenv("SUPPORTPULSE_MOCK", "1") == "1":
        return MockProvider(name=f"mock-{name}")
    mapping: dict[str, LLMProvider] = {
        "openai": OpenAIProvider(),
        "anthropic": AnthropicProvider(),
        "gemini": GeminiProvider(),
    }
    return mapping[name]

if __name__ == "__main__":
    req = LLMRequest(
        system_prompt="You are a concise SaaS support triage assistant.",
        user_prompt="SSO login fails with SAML_ERR_403 after certificate rotation.",
        model="gpt-4o-mini",
    )
    for target, model in [
        ("openai", "gpt-4o-mini"),
        ("anthropic", "claude-3-5-haiku-latest"),
        ("gemini", "gemini-2.5-flash"),
    ]:
        p = get_provider(target)
        res = call_with_retry(p, LLMRequest(req.system_prompt, req.user_prompt, model=model))
        print(f"{res.provider} | {res.model} | in={res.input_tokens} out={res.output_tokens} | USD {res.estimated_cost_usd:.6f}")
        print(f"  -> {res.content}")
