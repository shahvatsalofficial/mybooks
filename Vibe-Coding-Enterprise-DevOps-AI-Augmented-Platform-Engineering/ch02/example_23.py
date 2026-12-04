import json


def run_unified_gate(resources: list[dict]) -> dict:
    findings: list[str] = []
    for r in resources:
        if r.get("kind") == "Deployment":
            containers = r.get("spec", {}).get("template", {}).get("spec", {}).get("containers", [])
            findings.extend(validate_image_tags(containers))
    return {"status": "PASS" if not findings else "FAIL", "finding_count": len(findings), "findings": findings}
