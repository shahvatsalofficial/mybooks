from pathlib import Path
import httpx


def run_daily_job(
    work_dir: Path,
    fetched_items: list[dict],
    webhook_url: str,
    client: httpx.Client,
) -> dict[str, int | str]:
    lock_file = work_dir / "pricewatch.lock"
    state_file = work_dir / "alert_state.json"
    digest_file = work_dir / "daily_digest.html"

    with single_instance_lock(lock_file):
        alerted = notify_on_new_deals(fetched_items, state_file, webhook_url, client)
        render_html_digest(fetched_items, digest_file)

    return {
        "checked": len(fetched_items),
        "alerts_sent": len(alerted),
        "digest": digest_file.name,
    }


if __name__ == "__main__":
    wdir = Path("./pricewatch_data/auto")
    wdir.mkdir(parents=True, exist_ok=True)
    (wdir / "alert_state.json").unlink(missing_ok=True)

    items = [
        {"sku": "MECH-KB", "current_price": 79.0, "target_price": 85.0},
        {"sku": "USB-HUB", "current_price": 42.0, "target_price": 35.0},
    ]
    transport = httpx.MockTransport(lambda req: httpx.Response(200, text="ok"))
    with httpx.Client(transport=transport) as client:
        print(run_daily_job(wdir, items, "https://hooks.example.com/pw", client))
