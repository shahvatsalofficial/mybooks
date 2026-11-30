# solution_stretch_ch07.py
from vibeguard_debug.traceback_normalizer import normalize_traceback
from vibeguard_debug.log_correlator import correlate_by_trace_id, render_correlation_packet
from recipe_7_2_log_scrubber import scrub_log_text

def triage_bundle(
    raw_tb: str, log_lines: list[str], trace_id: str, project_root: str
) -> str:
    norm = normalize_traceback(raw_tb, project_root)
    events = correlate_by_trace_id(log_lines, trace_id)
    frames = ", ".join(f"{f.func_name}:{f.line_no}" for f in norm.app_frames)
    summary = f"{norm.exc_type}: {norm.exc_message} [{frames}]"
    return scrub_log_text(render_correlation_packet(trace_id, events, summary))
