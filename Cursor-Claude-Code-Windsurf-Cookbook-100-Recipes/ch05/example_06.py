from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


class DomainError(Exception):
    def __init__(self, status_code: int, code: str, title: str, detail: str) -> None:
        self.status_code = status_code
        self.code = code
        self.title = title
        self.detail = detail


def register_problem_handlers(app: FastAPI) -> None:
    @app.exception_handler(DomainError)
    async def handle_domain_error(request: Request, exc: DomainError) -> JSONResponse:
        trace_id = getattr(request.state, "trace_id", "unknown")
        return JSONResponse(
            status_code=exc.status_code,
            media_type="application/problem+json",
            content={
                "type": f"https://api.pulseledger.dev/errors/{exc.code}",
                "title": exc.title,
                "status": exc.status_code,
                "detail": exc.detail,
                "instance": str(request.url.path),
                "trace_id": trace_id,
            },
        )

    @app.exception_handler(RequestValidationError)
    async def handle_validation_error(request: Request, exc: RequestValidationError) -> JSONResponse:
        trace_id = getattr(request.state, "trace_id", "unknown")
        return JSONResponse(
            status_code=422,
            media_type="application/problem+json",
            content={
                "type": "https://api.pulseledger.dev/errors/validation-failed",
                "title": "Request Validation Failed",
                "status": 422,
                "detail": "One or more fields failed schema validation.",
                "errors": exc.errors(),
                "trace_id": trace_id,
            },
        )
