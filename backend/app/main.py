"""FastAPI entrypoint: CORS, routers, startup, exception handlers."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.api.v1.routes import generate, health, jobs, scan
from app.core.logging import configure_logging, get_logger
from app.core.security import RateLimitExceeded

configure_logging()
logger = get_logger(__name__)

app = FastAPI(title="StegoScan API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(generate.router, prefix="/api/v1")
app.include_router(scan.router, prefix="/api/v1")
app.include_router(jobs.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root route so GET / returns a valid response instead of 404."""
    return {
        "app": "StegoScan API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/api/v1/health",
    }


@app.on_event("startup")
async def startup():
    from app.core.dependencies import get_redis_client
    try:
        redis = get_redis_client()
        redis.ping()
        logger.info("redis_connected")
    except Exception as e:
        logger.error("redis_startup_failed", error=str(e))
        # Allow app to start so /health shows redis: disconnected; generate/scan will fail until Redis is up
        logger.warning("app_started_without_redis", msg="Start Redis (e.g. docker run -p 6379:6379 redis:7-alpine) then use the API")


@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={"detail": "Too Many Requests", "retry_after": exc.ttl},
    )


@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.exception("unhandled_error", error=str(exc))
    return JSONResponse(status_code=500, content={"detail": "Internal server error"})
