import httpx


def post_price_alert(client: httpx.Client, webhook_url: str, sku: str, price: float) -> dict:
    payload = {"event": "price_drop", "sku": sku, "price": price}
    resp = client.post(webhook_url, json=payload, timeout=5.0)
    resp.raise_for_status()
    data = resp.json()
    if "id" not in data:
        raise ValueError(f"Unexpected response schema: {data}")
    return data


if __name__ == "__main__":
    def webhook_stub(request: httpx.Request) -> httpx.Response:
        return httpx.Response(201, json={"id": "evt_9042", "status": "accepted"})

    with httpx.Client(transport=httpx.MockTransport(webhook_stub)) as client:
        ack = post_price_alert(client, "https://hooks.example.com/alerts", "MECH-KB", 79.0)
        print("Webhook ack:", ack)
