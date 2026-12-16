workflows = [
    {"name": "Ops_Incident_Summary", "vol_qtr": 420, "base_m": 35, "ai_m": 6, "verify_m": 7, "rate": 48},
    {"name": "Sales_RFP_First_Draft", "vol_qtr": 45, "base_m": 240, "ai_m": 45, "verify_m": 55, "rate": 72},
    {"name": "Finance_Variance_Notes", "vol_qtr": 60, "base_m": 90, "ai_m": 20, "verify_m": 48, "rate": 85},
]
capture, program_cost = 0.65, 11800  # Quarterly seats + training + champion time
total_net_value = 0.0
for w in workflows:
    net_hrs = ((w["base_m"] - w["ai_m"] - w["verify_m"]) / 60) * w["vol_qtr"]
    val = round(net_hrs * w["rate"] * capture, 2)
    total_net_value += val
    print(f"{w['name']:24} | NetHrs={net_hrs:6.1f} | CapturedVal=USD {val:9.2f}")
roi_pct = round(((total_net_value - program_cost) / program_cost) * 100, 1)
print(f"Total Captured=USD {total_net_value:.2f} | Cost=USD {program_cost} | Net ROI={roi_pct}%")
