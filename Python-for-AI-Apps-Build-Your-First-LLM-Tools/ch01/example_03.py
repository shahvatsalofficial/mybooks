import os
import time
from llm_gateway import LLMRequest, LLMResponse, estimate_cost

class MockProvider:
    def __init__(self, name: str = "mock") -> None:
        self.name = name

    def complete(self, req: LLMRequest) -> LLMResponse:
        t0 = time.perf_counter()
        snippet = req.user_prompt.strip().splitlines()[0][:60]
        content = f"[{self.name}:{req.model}] Triage OK for: {snippet}"
        in_tok = max(12, len(req.system_prompt.split()) + len(req.user_prompt.split()))
        out_tok = len(content.split())
        ms = round((time.perf_counter() - t0) * 1000, 2)
        return LLMResponse(
            provider=self.name,
            model=req.model,
            content=content,
            input_tokens=in_tok,
            output_tokens=out_tok,
            latency_ms=ms,
            estimated_cost_usd=estimate_cost(req.model, in_tok, out_tok),
        )

class OpenAIProvider:
    name = "openai"
    def complete(self, req: LLMRequest) -> LLMResponse:
        from openai import OpenAI
        t0 = time.perf_counter()
        client = OpenAI(api_key=os.environ["OPENAI_API_KEY"], timeout=20.0)
        res = client.chat.completions.create(
            model=req.model,
            temperature=req.temperature,
            max_tokens=req.max_tokens,
            messages=[
                {"role": "system", "content": req.system_prompt},
                {"role": "user", "content": req.user_prompt},
            ],
        )
        in_tok = res.usage.prompt_tokens if res.usage else 0
        out_tok = res.usage.completion_tokens if res.usage else 0
        return LLMResponse(
            provider=self.name,
            model=req.model,
            content=res.choices[0].message.content or "",
            input_tokens=in_tok,
            output_tokens=out_tok,
            latency_ms=round((time.perf_counter() - t0) * 1000, 2),
            estimated_cost_usd=estimate_cost(req.model, in_tok, out_tok),
        )

class AnthropicProvider:
    name = "anthropic"
    def complete(self, req: LLMRequest) -> LLMResponse:
        from anthropic import Anthropic
        t0 = time.perf_counter()
        client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"], timeout=20.0)
        res = client.messages.create(
            model=req.model,
            system=req.system_prompt,
            max_tokens=req.max_tokens,
            temperature=req.temperature,
            messages=[{"role": "user", "content": req.user_prompt}],
        )
        text = "".join(b.text for b in res.content if getattr(b, "type", "") == "text")
        in_tok = res.usage.input_tokens
        out_tok = res.usage.output_tokens
        return LLMResponse(
            provider=self.name,
            model=req.model,
            content=text,
            input_tokens=in_tok,
            output_tokens=out_tok,
            latency_ms=round((time.perf_counter() - t0) * 1000, 2),
            estimated_cost_usd=estimate_cost(req.model, in_tok, out_tok),
        )

class GeminiProvider:
    name = "gemini"
    def complete(self, req: LLMRequest) -> LLMResponse:
        from google import genai
        from google.genai import types
        t0 = time.perf_counter()
        client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
        cfg = types.GenerateContentConfig(
            system_instruction=req.system_prompt,
            temperature=req.temperature,
            max_output_tokens=req.max_tokens,
        )
        res = client.models.generate_content(
            model=req.model,
            contents=req.user_prompt,
            config=cfg,
        )
        usage = res.usage_metadata
        in_tok = getattr(usage, "prompt_token_count", 0) or 0
        out_tok = getattr(usage, "candidates_token_count", 0) or 0
        return LLMResponse(
            provider=self.name,
            model=req.model,
            content=res.text or "",
            input_tokens=in_tok,
            output_tokens=out_tok,
            latency_ms=round((time.perf_counter() - t0) * 1000, 2),
            estimated_cost_usd=estimate_cost(req.model, in_tok, out_tok),
        )
