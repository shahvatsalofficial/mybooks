# fstring_shortcuts.py — Everyday formatting and debug prints
completed_tasks = 17
total_tasks = 20
yearly_goal_mins = 12500

ratio = completed_tasks / total_tasks
print(f"Progress: {ratio:.1%} | Annual target: {yearly_goal_mins:,} mins")
print(f"Debug -> {completed_tasks=}, {total_tasks=}")
