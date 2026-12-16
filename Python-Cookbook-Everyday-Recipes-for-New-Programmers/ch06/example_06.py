import httpx


def send_heartbeat(client: httpx.Client, ping_url: str, checked: int) -> int:
    """Notify monitoring endpoint only after the batch completes cleanly."""
    resp = client.post(ping_url, json={"checked": checked, "status": "ok"}, timeout=5.0)
    resp.raise_for_status()
    return resp.status_code


if __name__ == "__main__":
    transport = httpx.MockTransport(lambda req: httpx.Response(200, text="OK"))
    with httpx.Client(transport=transport) as client:
        code = send_heartbeat(client, "https://hc-ping.example.com/pricewatch-daily", checked=12)
        print("Heartbeat status:", code)
