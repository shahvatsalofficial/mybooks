from urllib.parse import urljoin
from bs4 import BeautifulSoup


def extract_links(html: str, base_url: str) -> list[str]:
    soup = BeautifulSoup(html, "html.parser")
    links: list[str] = []
    for tag in soup.select("a[href]"):
        href = str(tag["href"]).strip()
        if not href or href.startswith("#"):
            continue
        links.append(urljoin(base_url, href))
    return links
