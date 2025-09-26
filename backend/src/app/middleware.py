import logging
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request

logger = logging.getLogger("pos")


class RequestIDMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        request_id = request.headers.get("X-Request-ID") or str(uuid4())
        # Add to scope for handlers
        request.state.request_id = request_id
        logger.info(
            "request.start", extra={"path": request.url.path, "rid": request_id}
        )
        response = await call_next(request)
        response.headers["X-Request-ID"] = request_id
        logger.info(
            "request.end",
            extra={
                "path": request.url.path,
                "rid": request_id,
                "status": response.status_code,
            },
        )
        return response
