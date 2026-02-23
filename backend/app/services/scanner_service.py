"""Orchestrates scan flow: validate image, save, enqueue task, return JobResult."""
import uuid

from app.core.config import settings
from app.repositories.job_repository import JobRepository
from app.models.internal import JobResult
from app.utils import file_handler

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg"}
MAX_SIZE_MB = settings.MAX_FILE_SIZE_MB


def _validate_image(filename: str | None, size_mb: float) -> None:
    if not filename:
        raise ValueError("Encrypted photo file is required")
    ext = "." + filename.rsplit(".", 1)[-1].lower() if "." in filename else ""
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError("Image must be PNG or JPG")
    if size_mb > MAX_SIZE_MB:
        raise ValueError(f"Image must be under {MAX_SIZE_MB}MB")


class ScannerService:
    def __init__(self, job_repo: JobRepository):
        self._job_repo = job_repo

    def scan(self, encrypted_photo):
        path = file_handler.save_temp_file(encrypted_photo)
        try:
            size_mb = file_handler.get_file_size_mb(path)
            _validate_image(encrypted_photo.filename, size_mb)
            job_id = str(uuid.uuid4())
            self._job_repo.create_job(job_id)
            from app.workers.tasks import scan_task
            scan_task.delay(job_id, path)
            return JobResult(job_id=job_id, status="pending")
        except Exception:
            file_handler.cleanup_temp_file(path)
            raise
