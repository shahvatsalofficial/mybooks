class BudgetExceededError(RuntimeError):
    pass

class TokenBudgetGuard:
    def __init__(self, max_usd: float) -> None:
        self.max_usd = max_usd
        self.spent_usd = 0.0

    def run(self, provider, req):
        if self.spent_usd >= self.max_usd:
            raise BudgetExceededError(f"Spent USD {self.spent_usd:.6f} >= limit USD {self.max_usd:.6f}")
        res = provider.complete(req)
        self.spent_usd += res.estimated_cost_usd
        return res
