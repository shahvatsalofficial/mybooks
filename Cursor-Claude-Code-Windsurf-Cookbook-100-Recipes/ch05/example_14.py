import contextvars
import uuid
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware

trace_id_ctx: contextvars.ContextVar[str] = contextvars.ContextVar("trace_id", default="none")


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        incoming = request.headers.get("X-Request-ID")
        trace_id = incoming if incoming and len(incoming) <= 64 else str(uuid.uuid4())
        request.state.trace_id = trace_id
        token = trace_id_ctx.set(trace_id)
        try:
            response = await call_next(request)
            response.headers["X-Request-ID"] = trace_id
            return response
        finally:
            trace_id_ctx.reset(token)
