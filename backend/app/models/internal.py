"""Internal dataclasses for inter-layer communication (not exposed to client)."""
from dataclasses import dataclass


@dataclass
class Job:
    job_id: str
    status: str
    result: bytes | None = None
    error: str | None = None


@dataclass
class JobResult:
    job_id: str
    status: str


@dataclass
class CapacityResult:
    max_bytes: int
    max_chars: int
    is_sufficient: bool
