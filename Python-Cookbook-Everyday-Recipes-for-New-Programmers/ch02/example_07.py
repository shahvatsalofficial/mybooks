from bs4 import BeautifulSoup
import httpx


def fetch_product_price(client: httpx.Client, item: dict) -> dict:
    resp = client.get(item["url"])
    resp.raise_for_status()
    content_type = resp.headers.get("content-type", "")

    if "application/json" in content_type:
        price = float(resp.json()["price"])
    else:
        soup = BeautifulSoup(resp.text, "html.parser")
        el = soup.select_one(".price")
        if el is None:
            raise ValueError(f"Missing .price selector for {item['sku']}")
        price = float(el.get_text(strip=True).lstrip("$").replace(",", ""))

    return {
        "sku": item["sku"],
        "current_price": price,
        "target_price": item["target_price"],
        "is_deal": price <= item["target_price"],
    }


if __name__ == "__main__":
    def router(request: httpx.Request) -> httpx.Response:
        if "api" in str(request.url):
            return httpx.Response(200, json={"price": 42.0}, headers={"content-type": "application/json"})
        return httpx.Response(200, text='<span class="price">$82.50</span>', headers={"content-type": "text/html"})

    watchlist = [
        {"sku": "MECH-KB", "target_price": 85.0, "url": "https://shop.example.com/kb"},
        {"sku": "USB-HUB", "target_price": 35.0, "url": "https://api.example.com/hub"},
    ]
    with httpx.Client(transport=httpx.MockTransport(router), timeout=5.0) as client:
        for target in watchlist:
            print(fetch_product_price(client, target))
