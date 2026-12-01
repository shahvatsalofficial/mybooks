NON_RETRYABLE = {"ValidationError", "KeyError", "ValueError"}

def route_failed_event(error_type: str, attempt: int, max_attempts: int = 5) -> dict:
    if error_type in NON_RETRYABLE:
        return {"action": "DLQ", "reason": "non_retryable_schema_error", "delay_sec": 0}
    if attempt >= max_attempts:
        return {"action": "DLQ", "reason": "retry_budget_exhausted", "delay_sec": 0}
    delay = min(60, 2 ** attempt)
    return {"action": "RETRY", "reason": "transient_failure", "delay_sec": delay}
