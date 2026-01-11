import logging
import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("api")

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time

        user_id = getattr(request.state, "user_id", "anonymous")

        logger.info(
            f"method={request.method} path={request.url.path} "
            f"status={response.status_code} user={user_id} "
            f"time={process_time:.4f}s"
        )
        return response
