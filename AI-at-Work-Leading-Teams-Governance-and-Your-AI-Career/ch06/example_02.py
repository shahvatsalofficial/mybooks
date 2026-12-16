REQUIRED_KEYS = ["metrics", "economic_buyer", "decision_criteria", "pain", "next_step"]

def validate_crm_note(note: dict) -> list:
    gaps = []
    for k in REQUIRED_KEYS:
        val = str(note.get(k, "")).strip()
        if not val or val.upper() == "UNKNOWN_FOLLOW_UP":
            gaps.append(f"MISSING_{k.upper()}")
    return gaps

sample_call = {
    "metrics": "Cut cold-chain spoilage by 18%",
    "economic_buyer": "UNKNOWN_FOLLOW_UP",
    "decision_criteria": "24/7 temperature telemetry + 4-hour SLA",
    "pain": "2 recent rejected loads at Chicago hub",
    "next_step": "Technical demo Tuesday 2pm",
}
print("CRM Coaching Flags:", validate_crm_note(sample_call))
