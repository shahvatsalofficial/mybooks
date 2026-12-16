# repl_vs_script_demo.py — Script mode requires explicit print() calls
minutes_per_day = 30
days_per_week = 5
weekly_total = minutes_per_day * days_per_week

# In REPL, typing `weekly_total` prints 150.
# In a script, you must use print() to see output:
print("Weekly study target (minutes):", weekly_total)
