"""All Redis operations for rate limiting."""
from redis import Redis


class RateLimitRepository:
    def __init__(self, redis_client: Redis):
        self._redis = redis_client

    def increment_request_count(self, key: str, window_seconds: int) -> int:
        pipe = self._redis.pipeline()
        pipe.incr(key)
        pipe.expire(key, window_seconds)
        results = pipe.execute()
        return results[0]

    def get_ttl(self, key: str) -> int:
        return self._redis.ttl(key)

    def get_current_count(self, key: str) -> int:
        val = self._redis.get(key)
        return int(val) if val else 0
