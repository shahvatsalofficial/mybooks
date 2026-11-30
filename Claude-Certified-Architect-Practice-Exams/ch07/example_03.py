if __name__ == "__main__":
    snap = PacingSnapshot(elapsed_minutes=80.0, answered_count=43)
    sample_hits = {"D1": 18, "D2": 13, "D3": 12, "D4": 11, "D5": 10}
    scaled, breakdown = score_exam(sample_hits)
    verdict = "PASS" if scaled >= 720.0 else "REVIEW"
    print(f"Pace: {snap.status()}")
    print(f"Scaled Score: {scaled} / 1000 ({verdict})")
    print(f"Domains (%): {breakdown}")
