"""Rate limiting using Redis."""
from typing import Annotated

from fastapi import Depends, Request
from fastapi.responses import JSONResponse

from app.core.dependencies import get_rate_limit_repository
from app.repositories.rate_limit_repository import RateLimitRepository


class RateLimiter:
    def __init__(self, max_requests: int, window_seconds: int):
        self.max_requests = max_requests
        self.window_seconds = window_seconds

    async def __call__(
        self,
        request: Request,
        repo: Annotated[RateLimitRepository, Depends(get_rate_limit_repository)],
    ) -> None:
        client_ip = request.client.host if request.client else "unknown"
        key = f"ratelimit:{client_ip}:{request.url.path}"
        count = repo.increment_request_count(key, self.window_seconds)
        if count > self.max_requests:
            ttl = repo.get_ttl(key)
            raise RateLimitExceeded(ttl=ttl)


class RateLimitExceeded(Exception):
    def __init__(self, ttl: int = 0):
        self.ttl = ttl
        super().__init__("Rate limit exceeded")
