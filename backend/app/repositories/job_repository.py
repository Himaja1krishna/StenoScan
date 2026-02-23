"""All Redis operations for job tracking."""
from app.core.config import settings
from app.models.internal import Job
from redis import Redis


class JobRepository:
    def __init__(self, redis_client: Redis):
        self._redis = redis_client
        self._ttl = settings.JOB_TTL_SECONDS

    def _key(self, job_id: str, suffix: str) -> str:
        return f"job:{job_id}:{suffix}"

    def create_job(self, job_id: str) -> None:
        key = self._key(job_id, "status")
        self._redis.set(key, "pending", ex=self._ttl)

    def update_status(self, job_id: str, status: str) -> None:
        key = self._key(job_id, "status")
        self._redis.set(key, status, ex=self._ttl)

    def store_result(self, job_id: str, data: bytes) -> None:
        key = self._key(job_id, "result")
        self._redis.set(key, data, ex=self._ttl)

    def store_error(self, job_id: str, message: str) -> None:
        key = self._key(job_id, "error")
        self._redis.set(key, message, ex=self._ttl)

    def get_job(self, job_id: str) -> Job | None:
        status_key = self._key(job_id, "status")
        status = self._redis.get(status_key)
        if status is None:
            return None
        status = status.decode("utf-8") if isinstance(status, bytes) else status
        result = self._redis.get(self._key(job_id, "result"))
        err = self._redis.get(self._key(job_id, "error"))
        error = err.decode("utf-8") if err else None
        return Job(job_id=job_id, status=status, result=result, error=error)

    def delete_job(self, job_id: str) -> None:
        for suffix in ("status", "result", "error"):
            self._redis.delete(self._key(job_id, suffix))
