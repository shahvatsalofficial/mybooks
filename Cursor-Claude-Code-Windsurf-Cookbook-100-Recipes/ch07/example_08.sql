SELECT pid, state, now() - state_change AS duration, left(query, 80) AS last_query
FROM pg_stat_activity
WHERE datname = 'pulseledger' AND state <> 'idle'
ORDER BY duration DESC LIMIT 10;
