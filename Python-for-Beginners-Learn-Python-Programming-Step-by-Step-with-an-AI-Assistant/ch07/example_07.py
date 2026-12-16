# test_monkeypatch_demo.py — Testing offline fallback with monkeypatch
import os


def get_mode() -> str:
    return "live" if os.getenv("OPENAI_API_KEY") else "offline"


def test_offline_when_key_missing(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert get_mode() == "offline"


def test_live_when_key_present(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-test-123")
    assert get_mode() == "live"
