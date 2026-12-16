BANNED_PHRASES = ["game-changer", "hope this finds you", "guaranteed 100%", "delve into"]

def check_outreach_draft(draft: str, icp_fleet_size: int, cold_chain: bool) -> dict:
    flags = [p for p in BANNED_PHRASES if p in draft.lower()]
    score = (40 if icp_fleet_size >= 25 else 15) + (40 if cold_chain else 10)
    status = "BLOCKED_REWRITE" if flags else ("PRIORITY_A" if score >= 75 else "NURTURE")
    return {"icp_score": score, "flags": flags, "route": status}

email = "Hi Sam — Noticed your Denver hub expansion. This is a game-changer for cold-chain."
print(check_outreach_draft(email, icp_fleet_size=60, cold_chain=True))
