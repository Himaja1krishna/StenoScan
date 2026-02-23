"""Pydantic models for API responses (filter output shape)."""
from pydantic import BaseModel


class GenerateResponse(BaseModel):
    job_id: str
    status: str
    message: str | None = None
    estimated_seconds: int | None = None


class ScanResponse(BaseModel):
    job_id: str
    status: str
    message: str | None = None


class JobStatusResponse(BaseModel):
    job_id: str
    status: str
    error: str | None = None
    download_url: str | None = None


class HealthResponse(BaseModel):
    status: str
    redis: str
    version: str
