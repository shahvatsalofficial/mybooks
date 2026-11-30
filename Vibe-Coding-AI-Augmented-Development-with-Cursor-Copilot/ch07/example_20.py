# case_study_triage_input.py
from vibeguard_debug.traceback_normalizer import normalize_traceback
from vibeguard_debug.log_correlator import correlate_by_trace_id, render_correlation_packet

RAW_TB = (
    'Traceback (most recent call last):\n'
    '  File "/usr/lib/python3.12/asyncio/runners.py", line 194, in run\n'
    '    return runner.run(main)\n'
    '  File "/app/src/ingest.py", line 28, in handle_webhook\n'
    '    return extract_currency(payload)\n'
    '  File "/app/src/ingest.py", line 14, in extract_currency\n'
    '    return payload.get("meta").get("currency", "USD")\n'
    "AttributeError: 'NoneType' object has no attribute 'get'\n"
)
