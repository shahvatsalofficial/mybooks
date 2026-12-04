import json

def triage_with_kev(findings_json: str, kev_cves: set[str]) -> list[str]:
    blocked: list[str] = []
    for item in json.loads(findings_json):
        cve = item["cve"]
        reachable = bool(item.get("reachable", False))
        epss = float(item.get("epss", 0.0))
        if reachable and (epss >= 0.50 or cve in kev_cves):
            blocked.append(cve)
    return blocked

sample = json.dumps([{"cve": "CVE-2026-0001", "epss": 0.04, "reachable": True}])
print(triage_with_kev(sample, {"CVE-2026-0001"}))
