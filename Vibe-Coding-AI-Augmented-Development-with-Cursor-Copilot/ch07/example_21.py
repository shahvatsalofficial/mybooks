# case_study_verified_fix.py
def extract_currency(payload: dict[str, object]) -> str:
    if not isinstance(payload, dict):
        raise ValueError("Webhook payload must be a JSON object")
    meta = payload.get("meta")
    if not isinstance(meta, dict):
        return "USD"
    currency = meta.get("currency", "USD")
    return str(currency) if currency else "USD"
