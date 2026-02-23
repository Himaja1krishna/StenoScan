"""GET /api/v1/health: Redis connectivity and version."""
from typing import Annotated

from fastapi import APIRouter, Depends
from redis import Redis

from app.core.config import settings
from app.core.dependencies import get_redis_client
from app.core.security import RateLimiter
from app.models.responses import HealthResponse

router = APIRouter(prefix="/health", tags=["health"])
health_limiter = RateLimiter(settings.RATE_LIMIT_HEALTH, settings.RATE_LIMIT_WINDOW_SECONDS)


@router.get("", response_model=HealthResponse)
async def health(
    redis: Annotated[Redis, Depends(get_redis_client)],
    _: Annotated[None, Depends(health_limiter)],
):
    try:
        redis.ping()
        redis_status = "connected"
    except Exception:
        redis_status = "disconnected"
    return HealthResponse(
        status="ok",
        redis=redis_status,
        version=settings.APP_VERSION,
    )
