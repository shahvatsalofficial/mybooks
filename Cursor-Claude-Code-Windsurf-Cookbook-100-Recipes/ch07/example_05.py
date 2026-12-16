import re
from cachetools import TTLCache
import httpx

_regex_cache: TTLCache[str, re.Pattern[str]] = TTLCache(maxsize=1024, ttl=3600)


def get_tenant_filter_regex(pattern: str) -> re.Pattern[str]:
    compiled = _regex_cache.get(pattern)
    if compiled is None:
        compiled = re.compile(pattern)
        _regex_cache[pattern] = compiled
    return compiled


def create_shared_http_client() -> httpx.AsyncClient:
    return httpx.AsyncClient(
        timeout=httpx.Timeout(5.0, connect=1.5),
        limits=httpx.Limits(max_connections=100, max_keepalive_connections=20),
    )
