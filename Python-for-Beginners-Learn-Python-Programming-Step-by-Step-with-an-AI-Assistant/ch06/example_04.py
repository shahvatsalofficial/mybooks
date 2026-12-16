# ai_summarizer.py — OpenAI-compatible POST structure with offline fallback
import os
import requests


def summarize_sessions(sessions: list[dict]) -> str:
    """Return a study tip from an LLM API, or an offline summary if no key."""
    api_key = os.getenv("OPENAI_API_KEY")
    total_mins = sum(s["minutes"] for s in sessions)
    if not api_key:
        return f"[Offline Mode] Logged {len(sessions)} sessions ({total_mins} mins)."

    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": f"Encourage {total_mins}m study."}],
    }
    resp = requests.post(
        "https://api.openai.com/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=15,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


sample = [{"topic": "APIs", "minutes": 45}]
print(summarize_sessions(sample))
