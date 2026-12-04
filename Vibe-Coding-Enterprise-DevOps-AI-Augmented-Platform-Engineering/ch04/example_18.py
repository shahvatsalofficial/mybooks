import re

RATE_GUARD_RE = re.compile(r"slo:http_requests:\w+\{[^}]*\}\s*>\s*([0-9.]+)")


def check_low_qps_guard(rule_expr: str, min_qps: float = 0.5) -> list[str]:
    match = RATE_GUARD_RE.search(rule_expr)
    if not match:
        return ["Burn-rate rule lacks minimum request-rate guard"]
    configured = float(match.group(1))
    if configured < min_qps:
        return [f"Request-rate guard {configured} is below {min_qps} QPS"]
    return []
