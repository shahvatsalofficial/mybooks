def triage_ai_request(trains_on_data: bool, has_sso: bool, data_tier: int, automated_decision: bool) -> str:
    if trains_on_data and data_tier >= 2:
        return "REJECT: Vendor trains on non-public data."
    if automated_decision:
        return "ESCALATE_LEGAL: Autonomous high-risk decision requires Legal & HR review."
    if data_tier <= 2 and has_sso:
        return "FAST_TRACK_48H: Low risk; IT SSO verification only."
    return "STANDARD_5DAY: Security DPA and data-flow review required."

requests = [
    ("Meeting Note Plugin", False, True, 2, False),
    ("Resume Screener Bot", False, True, 4, True),
    ("Free PDF Summarizer", True, False, 3, False),
]
for name, trains, sso, tier, auto in requests:
    print(f"{name:22} -> {triage_ai_request(trains, sso, tier, auto)}")
