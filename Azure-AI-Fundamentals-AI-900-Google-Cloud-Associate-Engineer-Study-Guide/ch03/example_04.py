import requests

def check_prompt_safety(endpoint: str, key: str, text: str) -> dict:
    url = f"{endpoint.rstrip('/')}/contentsafety/text:analyze?api-version=2024-09-01"
    resp = requests.post(url, headers={"Ocp-Apim-Subscription-Key": key}, json={"text": text}, timeout=10)
    resp.raise_for_status()
    cats = resp.json().get("categoriesAnalysis", [])
    blocked = [c["category"] for c in cats if c.get("severity", 0) >= 4]
    return {"allowed": len(blocked) == 0, "blocked_categories": blocked}
