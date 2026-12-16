def select_ai_provider(region: str, azure_healthy: bool, gcp_healthy: bool) -> dict:
    if region.startswith("az-") and azure_healthy:
        return {"provider": "azure_openai", "model": "gpt-4o-mini", "auth": "Entra_ID"}
    if gcp_healthy:
        return {"provider": "vertex_ai", "model": "gemini-1.5-flash-002", "auth": "ADC_IAM"}
    if azure_healthy:
        return {"provider": "azure_openai", "model": "gpt-4o-mini", "auth": "Entra_ID"}
    raise RuntimeError("No healthy multi-cloud AI inference provider available.")

print(select_ai_provider("az-eastus", azure_healthy=False, gcp_healthy=True))
