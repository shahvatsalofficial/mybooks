def route_for_compliance(doc_result):
    low_conf = [e for e in doc_result.entities if e.confidence_score < 0.80]
    status = "MANUAL_REVIEW" if low_conf else "AUTO_APPROVED"
    return {"status": status, "redacted": doc_result.redacted_text, "flagged": len(low_conf)}
