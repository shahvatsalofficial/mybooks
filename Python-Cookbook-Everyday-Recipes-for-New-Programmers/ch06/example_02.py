import json
from pathlib import Path
import httpx


def notify_on_new_deals(
    items: list[dict],
    state_path: Path,
    webhook_url: str,
    client: httpx.Client,
) -> list[str]:
    state: dict[str, float] = {}
    if state_path.exists():
        state = json.loads(state_path.read_text(encoding="utf-8"))

    sent_skus: list[str] = []
    for item in items:
        sku = item["sku"]
        price = float(item["current_price"])
        target = float(item["target_price"])
        already_alerted = state.get(sku)

        if price <= target and (already_alerted is None or price < already_alerted):
            msg = f"PriceWatch Deal: {sku} is now ${price:.2f} (target ${target:.2f})"
            resp = client.post(webhook_url, json={"text": msg}, timeout=5.0)
            resp.raise_for_status()
            state[sku] = price
            sent_skus.append(sku)

    state_path.write_text(json.dumps(state, indent=2), encoding="utf-8")
    return sent_skus


if __name__ == "__main__":
    state_file = Path("./sandbox_alert_state.json")
    state_file.unlink(missing_ok=True)

    def stub_hook(req: httpx.Request) -> httpx.Response:
        print("WEBHOOK SENT:", json.loads(req.content)["text"])
        return httpx.Response(200, text="ok")

    deals = [{"sku": "MECH-KB", "current_price": 79.0, "target_price": 85.0}]
    with httpx.Client(transport=httpx.MockTransport(stub_hook)) as client:
        print("Run 1 alerted:", notify_on_new_deals(deals, state_file, "https://hooks.example.com/1", client))
        print("Run 2 alerted:", notify_on_new_deals(deals, state_file, "https://hooks.example.com/1", client))
