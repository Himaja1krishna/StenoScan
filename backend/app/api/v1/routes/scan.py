"""POST /api/v1/scan: accept encrypted photo, return job_id."""
from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile

from app.core.config import settings
from app.core.dependencies import get_scanner_service
from app.core.security import RateLimiter
from app.models.responses import ScanResponse
from app.services.scanner_service import ScannerService

router = APIRouter(prefix="/scan", tags=["scan"])
scan_limiter = RateLimiter(settings.RATE_LIMIT_SCAN, settings.RATE_LIMIT_WINDOW_SECONDS)


@router.post("", response_model=ScanResponse, status_code=202)
async def scan(
    encrypted_photo: Annotated[UploadFile, File(alias="encrypted_photo")],
    _: Annotated[None, Depends(scan_limiter)],
    service: Annotated[ScannerService, Depends(get_scanner_service)],
):
    result = service.scan(encrypted_photo)
    return ScanResponse(job_id=result.job_id, status=result.status, message="Job queued")
