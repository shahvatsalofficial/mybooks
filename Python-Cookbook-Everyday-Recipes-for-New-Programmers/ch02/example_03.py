import httpx


def fetch_all_pages(client: httpx.Client, endpoint: str, token: str) -> list[dict]:
    items: list[dict] = []
    page = 1
    headers = {"Authorization": f"Bearer {token}", "Accept": "application/json"}

    while True:
        resp = client.get(endpoint, params={"page": page, "limit": 2}, headers=headers)
        resp.raise_for_status()
        payload = resp.json()
        items.extend(payload.get("results", []))
        if not payload.get("next_page"):
            break
        page += 1
    return items


if __name__ == "__main__":
    pages = {
        "1": {"results": [{"sku": "A1", "price": 12.0}, {"sku": "A2", "price": 18.5}], "next_page": 2},
        "2": {"results": [{"sku": "A3", "price": 9.99}], "next_page": None},
    }

    def fake_api(request: httpx.Request) -> httpx.Response:
        if request.headers.get("Authorization") != "Bearer demo-token":
            return httpx.Response(401, json={"error": "unauthorized"})
        p = request.url.params.get("page", "1")
        return httpx.Response(200, json=pages[p])

    with httpx.Client(transport=httpx.MockTransport(fake_api)) as client:
        all_items = fetch_all_pages(client, "https://api.example.com/v1/prices", "demo-token")
        print(f"Fetched {len(all_items)} items:", [x["sku"] for x in all_items])
