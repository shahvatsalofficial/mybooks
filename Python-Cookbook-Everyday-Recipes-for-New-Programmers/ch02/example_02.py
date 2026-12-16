from bs4 import BeautifulSoup

SAMPLE_HTML = """
<main>
  <article class="product-card" data-sku="MECH-KB">
    <h2 class="title">Compact Mechanical Keyboard</h2>
    <span class="price">$84.50</span>
    <span class="stock in-stock">In Stock</span>
  </article>
  <article class="product-card" data-sku="USB-HUB">
    <h2 class="title">USB-C 7-Port Hub</h2>
    <span class="price">$29.99</span>
    <span class="stock out-of-stock">Out of Stock</span>
  </article>
</main>
"""


def parse_products(html: str) -> list[dict[str, str | float]]:
    soup = BeautifulSoup(html, "html.parser")
    results: list[dict[str, str | float]] = []

    for card in soup.select("article.product-card"):
        sku = str(card.get("data-sku", "")).strip()
        title_el = card.select_one("h2.title")
        price_el = card.select_one("span.price")
        stock_el = card.select_one("span.stock")
        if not (sku and title_el and price_el and stock_el):
            continue

        raw_price = price_el.get_text(strip=True).lstrip("$").replace(",", "")
        results.append(
            {
                "sku": sku,
                "title": title_el.get_text(strip=True),
                "price": float(raw_price),
                "stock": stock_el.get_text(strip=True),
            }
        )
    return results


if __name__ == "__main__":
    for item in parse_products(SAMPLE_HTML):
        print(f"{item['sku']} | ${item['price']:.2f} | {item['stock']}")
