from functools import wraps
from time import time
from collections import defaultdict
import threading


class RateLimiter:
    """
    Simple in-memory rate limiter to prevent abuse of chat endpoints.
    """
    def __init__(self, max_requests: int = 10, window_seconds: int = 60):
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self.requests = defaultdict(list)  # user_id -> list of request timestamps
        self.lock = threading.Lock()

    def is_allowed(self, user_id: str) -> bool:
        """
        Check if a request from the given user is allowed based on rate limits.
        """
        with self.lock:
            now = time()
            # Remove requests older than the window
            self.requests[user_id] = [
                req_time for req_time in self.requests[user_id]
                if now - req_time < self.window_seconds
            ]

            # Check if user is within the rate limit
            if len(self.requests[user_id]) < self.max_requests:
                # Add current request
                self.requests[user_id].append(now)
                return True

            return False


# Global rate limiter instance
chat_rate_limiter = RateLimiter(max_requests=10, window_seconds=60)


def rate_limit_check(user_id: str) -> bool:
    """
    Check if a request from the given user is allowed based on rate limits.
    """
    return chat_rate_limiter.is_allowed(user_id)