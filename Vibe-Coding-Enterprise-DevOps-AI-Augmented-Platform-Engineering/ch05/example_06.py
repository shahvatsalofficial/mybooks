sample_cves = json.dumps([
    {"cve": "CVE-2024-3094", "epss": 0.91, "reachable": True, "fixed_version": "5.6.2"},
    {"cve": "CVE-2023-44487", "epss": 0.24, "reachable": True, "fixed_version": "1.25.3"},
    {"cve": "CVE-2022-99999", "epss": 0.88, "reachable": False, "fixed_version": "2.1.0"},
])
result = evaluate_cve_gate(sample_cves)
print("Blocked:", result["blocked"])
print("Scheduled:", result["scheduled"])
