from llm_gateway import LLMRequest, LLMResponse
from providers import MockProvider
from run_gateway import TransientLLMError, call_with_retry

class MockFlakyProvider(MockProvider):
    def __init__(self) -> None:
        super().__init__(name="mock-flaky")
        self.calls = 0

    def complete(self, req: LLMRequest) -> LLMResponse:
        self.calls += 1
        if self.calls < 3:
            raise TransientLLMError(f"Simulated 429 on attempt {self.calls}")
        return super().complete(req)

flaky = MockFlakyProvider()
res = call_with_retry(flaky, LLMRequest("Sys", "Test ticket"), max_attempts=3, base_delay_s=0.01)
print(f"Succeeded on attempt {flaky.calls}: {res.content}")
