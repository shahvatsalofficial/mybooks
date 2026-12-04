import json

FAILURE_SIGNATURES = {
    "db_pool_exhausted": ("QueuePool limit", "remaining connection slots"),
    "upstream_timeout": ("504 Gateway Timeout", "context deadline exceeded"),
    "oom_killed": ("OOMKilled", "Exit Code: 137"),
}
