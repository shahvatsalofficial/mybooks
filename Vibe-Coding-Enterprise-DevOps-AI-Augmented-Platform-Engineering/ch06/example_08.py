inc = json.dumps({
    "incident_id": "INC-2026-418",
    "title": "Checkout API Connection Pool Exhaustion",
    "summary": "Missing pool-timeout alert and unguarded retry storm saturated primary DB connections.",
    "timeline": [
        {"ts": "03:14Z", "event": "Alert fired: Checkout p99 > 4s"},
        {"ts": "03:22Z", "event": "Read-only triage identified QueuePool saturation"},
        {"ts": "03:29Z", "event": "Mitigated via traffic-shedding rate limit"},
    ],
    "actions": [{"owner": "@platform-sre", "task": "Add jittered exponential backoff", "due": "2026-12-10"}],
})
print(synthesize_postmortem(inc))
