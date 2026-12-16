from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware


class ApiDeprecationMiddleware(BaseHTTPMiddleware):
    SUNSET_DATE = "Wed, 30 Jun 2027 23:59:59 GMT"

    async def dispatch(self, request: Request, call_next) -> Response:
        response = await call_next(request)
        if request.url.path.startswith("/v1/legacy"):
            response.headers["Deprecation"] = "true"
            response.headers["Sunset"] = self.SUNSET_DATE
            response.headers["Link"] = '<https://api.pulseledger.dev/v2/docs>; rel="successor-version"'
        return response
