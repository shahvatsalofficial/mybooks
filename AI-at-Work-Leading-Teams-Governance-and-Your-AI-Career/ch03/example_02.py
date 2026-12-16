annual_cost = 42000  # 100 seats + training + champion backfill
gross_annual_value = 148000  # Verified net hours * hourly rate
for label, capture in [("Conservative", 0.40), ("Base", 0.65), ("Optimistic", 0.80)]:
    net_val = gross_annual_value * capture
    payback_wks = round((annual_cost / net_val) * 52, 1)
    roi = round(((net_val - annual_cost) / annual_cost) * 100, 1)
    print(f"{label:12} | NetVal=USD {net_val:8.0f} | Payback={payback_wks:4.1f} wks | ROI={roi:5.1f}%")
