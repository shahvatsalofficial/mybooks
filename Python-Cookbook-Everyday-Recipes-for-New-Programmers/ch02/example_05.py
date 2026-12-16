from pathlib import Path
import httpx


def download_stream(client: httpx.Client, url: str, dest: Path, chunk_size: int = 8192) -> int:
    """Stream a binary or large text file to disk in constant memory."""
    dest.parent.mkdir(parents=True, exist_ok=True)
    total_bytes = 0
    with client.stream("GET", url, timeout=15.0) as resp:
        resp.raise_for_status()
        with dest.open("wb") as handle:
            for chunk in resp.iter_bytes(chunk_size=chunk_size):
                handle.write(chunk)
                total_bytes += len(chunk)
    return total_bytes


if __name__ == "__main__":
    def large_csv_stub(request: httpx.Request) -> httpx.Response:
        return httpx.Response(200, content=b"sku,price\nMECH-KB,82.50\n" * 50)

    out_file = Path("./sandbox_catalog_download.csv")
    with httpx.Client(transport=httpx.MockTransport(large_csv_stub)) as client:
        size = download_stream(client, "https://cdn.example.com/catalog.csv", out_file, chunk_size=128)
        print(f"Downloaded {size} bytes to {out_file.name}")
