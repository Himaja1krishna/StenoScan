"""Pydantic models for incoming request validation."""
from pydantic import BaseModel


class GenerateRequest(BaseModel):
    """Generate endpoint: body is empty; files are validated in service."""

    class Config:
        extra = "forbid"


class ScanRequest(BaseModel):
    """Scan endpoint: body is empty; file is validated in service."""

    class Config:
        extra = "forbid"
