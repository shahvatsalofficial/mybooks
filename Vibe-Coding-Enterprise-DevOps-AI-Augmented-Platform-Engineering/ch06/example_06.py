sample_logs = json.dumps([
    "ERROR db: QueuePool limit of size 20 overflow 10 reached",
    "ERROR db: remaining connection slots are reserved",
    "WARN proxy: context deadline exceeded calling auth",
    "ERROR db: QueuePool limit of size 20 overflow 10 reached",
])
print(rank_hypotheses(sample_logs))
