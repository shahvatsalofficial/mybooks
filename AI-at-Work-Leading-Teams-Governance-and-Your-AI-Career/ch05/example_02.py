start_cash, min_covenant = 420000, 150000
weekly_base_net = [15000, -45000, -80000, -95000, 20000, 35000]
for scenario, mult in [("Base", 1.0), ("Downside_Collections_-20%", 1.35)]:
    bal, trough = start_cash, start_cash
    for w in weekly_base_net:
        bal += (w * mult if w < 0 else w)
        trough = min(trough, bal)
    breach = "BREACH" if trough < min_covenant else "SAFE"
    print(f"{scenario:26} | Trough=USD {trough:9.0f} | Covenant={breach}")
