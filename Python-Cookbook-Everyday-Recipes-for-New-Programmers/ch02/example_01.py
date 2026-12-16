import httpx


def fetch_text(url: str) -> tuple[int, str]:
    """Fetch a URL safely with explicit timeouts and status validation."""
    timeout = httpx.Timeout(connect=3.0, read=8.0, write=5.0, pool=5.0)
    headers = {"User-Agent": "PriceWatchBot/1.0 (+https://example.org/bot)"}

    with httpx.Client(timeout=timeout, headers=headers, follow_redirects=True) as client:
        response = client.get(url)
        response.raise_for_status()
        return response.status_code, response.text


if __name__ == "__main__":
    # Using httpx.MockTransport so this recipe runs offline deterministically
    def mock_handler(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, text="<html><body><h1>OK</h1></body></html>")

    transport = httpx.MockTransport(mock_handler)
    with httpx.Client(transport=transport) as client:
        resp = client.get("https://example.com/health")
        print(f"Status={resp.status_code}, Length={len(resp.text)}")
