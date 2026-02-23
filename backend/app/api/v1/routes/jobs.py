"""GET /api/v1/jobs/{job_id}: poll status; return image stream when complete."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse

from app.core.dependencies import get_job_repository
from app.models.responses import JobStatusResponse
from app.repositories.job_repository import JobRepository

router = APIRouter(prefix="/jobs", tags=["jobs"])


@router.get("/{job_id}")
async def get_job(
    job_id: str,
    repo: Annotated[JobRepository, Depends(get_job_repository)],
):
    job = repo.get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    if job.status == "failed":
        return JobStatusResponse(job_id=job_id, status=job.status, error=job.error)
    if job.status in ("pending", "processing"):
        return JobStatusResponse(job_id=job_id, status=job.status)
    if job.status == "complete" and job.result:
        # Do not delete here: in-flight or duplicate polls would get 404. Let Redis TTL (10 min) clean up.
        return StreamingResponse(
            iter([job.result]),
            media_type="image/png",
            headers={"Content-Disposition": "attachment; filename=result.png"},
        )
    return JobStatusResponse(job_id=job_id, status=job.status or "unknown")