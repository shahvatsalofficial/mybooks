APPROVED_REGIONS = {"eastus", "us-central1", "us"}

def audit_compliance(resources: list[dict]) -> list[str]:
    violations = []
    for r in resources:
        if r["region"] not in APPROVED_REGIONS:
            violations.append(f"RESIDENCY_FAIL: {r['name']} in {r['region']}")
        if r.get("static_keys_enabled", False):
            violations.append(f"KEY_POLICY_FAIL: {r['name']} allows static API/JSON keys")
    return violations

sample = [
    {"name": "aoai-finsight-01", "region": "eastus", "static_keys_enabled": False},
    {"name": "bq-eu-rogue", "region": "europe-west3", "static_keys_enabled": True},
]
print("\n".join(audit_compliance(sample)))
