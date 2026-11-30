EXAMPLES = {
    "billing": ("Charge twice on INV-44", '{"route": "billing", "urgent": true}'),
    "auth": ("SSO SAML loop on login", '{"route": "identity", "urgent": true}'),
    "docs": ("Typo in API guide", '{"route": "docs", "urgent": false}'),
}

def build_few_shot(categories: list[str]) -> str:
    blocks = [
        f"<example><in>{EXAMPLES[c][0]}</in><out>{EXAMPLES[c][1]}</out></example>"
        for c in categories if c in EXAMPLES
    ]
    return "\n".join(blocks)

print(build_few_shot(["billing", "auth"]))
