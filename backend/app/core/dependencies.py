"""FastAPI dependency injection."""
from typing import Annotated

from fastapi import Depends
from redis import Redis

from app.core.config import settings
from app.repositories.job_repository import JobRepository
from app.repositories.rate_limit_repository import RateLimitRepository
from app.services.generator_service import GeneratorService
from app.services.scanner_service import ScannerService


def get_redis_client() -> Redis:
    return Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        password=settings.REDIS_PASSWORD,
        decode_responses=False,
    )


def get_job_repository(redis: Annotated[Redis, Depends(get_redis_client)]) -> JobRepository:
    return JobRepository(redis)


def get_rate_limit_repository(
    redis: Annotated[Redis, Depends(get_redis_client)],
) -> RateLimitRepository:
    return RateLimitRepository(redis)


def get_generator_service(
    job_repo: Annotated[JobRepository, Depends(get_job_repository)],
) -> GeneratorService:
    return GeneratorService(job_repo)


def get_scanner_service(
    job_repo: Annotated[JobRepository, Depends(get_job_repository)],
) -> ScannerService:
    return ScannerService(job_repo)
