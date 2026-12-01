def check_layer_cache_order(content: str) -> list[str]:
    """Ensure dependency manifests are copied before broad 'COPY . .' statements."""
    lines = [ln.strip() for ln in content.splitlines() if ln.strip()]
    copy_all_idx = next((i for i, l in enumerate(lines) if l.startswith("COPY . ")), None)
    manifest_idx = next(
        (i for i, l in enumerate(lines) if "requirements.txt" in l or "package-lock.json" in l),
        None,
    )
    if copy_all_idx is not None and (manifest_idx is None or manifest_idx > copy_all_idx):
        return ["'COPY . .' appears before dependency manifest; layer cache will bust"]
    return []
