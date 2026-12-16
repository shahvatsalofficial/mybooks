# test_http_mocking.py
import os
import httpx
import pytest


def get_api_price(client: httpx.Client, sku: str) -> float:
    token = os.environ["PRICEWATCH_TOKEN"]
    resp = client.get(
        f"https://api.example.com/items/{sku}",
        headers={"Authorization": f"Bearer {token}"},
    )
    resp.raise_for_status()
    return float(resp.json()["price"])


@pytest.fixture
def mock_client() -> httpx.Client:
    def handler(request: httpx.Request) -> httpx.Response:
        if request.headers.get("Authorization") != "Bearer secret-ci":
            return httpx.Response(401, json={"error": "unauthorized"})
        if request.url.path.endswith("/MECH-KB"):
            return httpx.Response(200, json={"price": 79.99})
        return httpx.Response(404, json={"error": "not found"})

    return httpx.Client(transport=httpx.MockTransport(handler))


def test_get_api_price_success(
    monkeypatch: pytest.MonkeyPatch,
    mock_client: httpx.Client,
) -> None:
    monkeypatch.setenv("PRICEWATCH_TOKEN", "secret-ci")
    assert get_api_price(mock_client, "MECH-KB") == 79.99


def test_get_api_price_missing_sku_raises(
    monkeypatch: pytest.MonkeyPatch,
    mock_client: httpx.Client,
) -> None:
    monkeypatch.setenv("PRICEWATCH_TOKEN", "secret-ci")
    with pytest.raises(httpx.HTTPStatusError):
        get_api_price(mock_client, "UNKNOWN")
