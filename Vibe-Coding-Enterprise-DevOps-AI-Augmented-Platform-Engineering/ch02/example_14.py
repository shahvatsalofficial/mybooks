import re

SEMVER_OR_DIGEST = re.compile(r"^.+(@sha256:[a-f0-9]{64}|:v?\d+\.\d+\.\d+(-[a-zA-Z0-9.]+)?)$")


def validate_image_tags(containers: list[dict]) -> list[str]:
    errors: list[str] = []
    for c in containers:
        image = c.get("image", "")
        if not image or image.endswith(":latest") or not SEMVER_OR_DIGEST.match(image):
            errors.append(f"Unpinned or mutable image rejected: {image}")
    return errors
