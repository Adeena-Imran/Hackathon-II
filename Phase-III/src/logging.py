import logging
from fastapi import Request
import time
import json
from typing import Dict, Any


class LoggingMiddleware:
    """
    Custom logging middleware to log requests and responses.
    """
    def __init__(self, app):
        self.app = app
        self.logger = self.setup_logger()

    def setup_logger(self):
        """
        Set up the logger with appropriate handlers and formatters.
        """
        logger = logging.getLogger("ai-todo-chatbot")
        logger.setLevel(logging.INFO)

        # Prevent duplicate handlers if logger already has handlers
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter(
                '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
            )
            handler.setFormatter(formatter)
            logger.addHandler(handler)

        return logger

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)

        request = Request(scope)
        start_time = time.time()

        # Capture response for logging
        response_body = []

        async def send_wrapper(message):
            if message["type"] == "http.response.body":
                response_body.append(message.get("body", b""))
            return await send(message)

        # Process the request
        await self.app(scope, receive, send_wrapper)

        # Calculate duration
        process_time = time.time() - start_time

        # Log the request
        self.logger.info(
            f"Request: {request.method} {request.url.path} "
            f"Process Time: {process_time:.4f}s "
            f"User-Agent: {request.headers.get('user-agent', 'Unknown')}"
        )