good = [{"name": "api", "image": "ghcr.io/org/payments:v1.4.2"}]
bad = [{"name": "sidecar", "image": "fluent/fluent-bit:latest"}]
assert validate_image_tags(good) == []
assert len(validate_image_tags(bad)) == 1
print("IMAGE_TAG_GATE: VERIFIED")
