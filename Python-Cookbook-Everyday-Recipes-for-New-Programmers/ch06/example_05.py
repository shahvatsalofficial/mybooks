def render_markdown_summary(items: list[dict]) -> str:
    lines = [
        "| SKU | Current | Target | Status |",
        "| :--- | ---: | ---: | :--- |",
    ]
    for item in items:
        sku = str(item["sku"]).replace("|", "\\|")
        price = float(item["current_price"])
        target = float(item["target_price"])
        status = "DEAL" if price <= target else "WATCH"
        lines.append(f"| {sku} | ${price:.2f} | ${target:.2f} | {status} |")
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"sku": "MECH-KB", "current_price": 79.0, "target_price": 85.0},
        {"sku": "USB-HUB", "current_price": 42.0, "target_price": 35.0},
    ]
    print(render_markdown_summary(sample))
