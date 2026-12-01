import re

DB_CALL_RE = re.compile(
    r"\b(prisma\.\w+\.(?:find|create|update|delete)|pool\.query|sqlx::query)\b"
)
HTTP_HANDLER_RE = re.compile(r"(fastify\.(?:get|post)|app\.(?:get|post)|axum::routing)")

def check_layer_boundary(source: str, filename: str) -> list[str]:
    """Flag direct database calls inside HTTP transport handler files."""
    if not HTTP_HANDLER_RE.search(source):
        return []
    matches = DB_CALL_RE.findall(source)
    return [f"{filename}: Direct DB call '{m}' inside HTTP layer." for m in matches]
