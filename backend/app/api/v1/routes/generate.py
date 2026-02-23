"""POST /api/v1/generate: accept photo + QR image, return job_id."""
from typing import Annotated

from fastapi import APIRouter, Depends, File, UploadFile
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.core.dependencies import get_generator_service
from app.core.security import RateLimiter
from app.models.responses import GenerateResponse
from app.services.generator_service import GeneratorService

router = APIRouter(prefix="/generate", tags=["generate"])
generate_limiter = RateLimiter(settings.RATE_LIMIT_GENERATE, settings.RATE_LIMIT_WINDOW_SECONDS)


@router.post("", response_model=GenerateResponse, status_code=202)
async def generate(
    user_photo: Annotated[UploadFile, File(alias="user_photo")],
    qr_image: Annotated[UploadFile, File(alias="qr_image")],
    _: Annotated[None, Depends(generate_limiter)],
    service: Annotated[GeneratorService, Depends(get_generator_service)],
):
    result = service.generate(user_photo, qr_image)
    return GenerateResponse(
        job_id=result.job_id,
        status=result.status,
        message="Job queued",
        estimated_seconds=30,
    )
