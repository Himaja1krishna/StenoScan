"""Orchestrates generate flow: validate, save, enqueue task, return JobResult."""
import uuid

from app.core.config import settings
from app.models.internal import CapacityResult, JobResult
from app.repositories.job_repository import JobRepository
from app.utils import file_handler, qr_reader, steganography
from app.workers.tasks import generate_task

ALLOWED_PHOTO_EXTENSIONS = {".png", ".jpg", ".jpeg"}
MAX_SIZE_MB = settings.MAX_FILE_SIZE_MB


def _validate_inputs(photo_filename: str | None, photo_size_mb: float) -> None:
    if not photo_filename:
        raise ValueError("Photo file is required")
    ext = "." + photo_filename.rsplit(".", 1)[-1].lower() if "." in photo_filename else ""
    if ext not in ALLOWED_PHOTO_EXTENSIONS:
        raise ValueError("Photo must be PNG or JPG")
    if photo_size_mb > MAX_SIZE_MB:
        raise ValueError(f"Photo must be under {MAX_SIZE_MB}MB")


def _validate_qr_image(qr_path: str) -> str:
    return qr_reader.read_upi_from_image(qr_path)


def _check_capacity(photo_path: str, upi_string: str) -> CapacityResult:
    needed = len(upi_string.encode("utf-8")) + len(steganography.DELIMITER)
    max_bytes = steganography.calculate_capacity(photo_path)
    return CapacityResult(
        max_bytes=max_bytes,
        max_chars=max_bytes,
        is_sufficient=max_bytes >= needed,
    )


class GeneratorService:
    def __init__(self, job_repo: JobRepository):
        self._job_repo = job_repo

    def generate(self, user_photo, qr_image):
        photo_path = file_handler.save_temp_file(user_photo)
        try:
            size_mb = file_handler.get_file_size_mb(photo_path)
            _validate_inputs(user_photo.filename, size_mb)
            qr_path = file_handler.save_temp_file(qr_image)
            try:
                upi_string = _validate_qr_image(qr_path)
                cap = _check_capacity(photo_path, upi_string)
                if not cap.is_sufficient:
                    raise ValueError("Photo is too small to hide this UPI data")
                job_id = str(uuid.uuid4())
                self._job_repo.create_job(job_id)
                generate_task.delay(job_id, photo_path, qr_path)
                return JobResult(job_id=job_id, status="pending")
            except Exception:
                file_handler.cleanup_temp_file(qr_path)
                raise
        except Exception:
            file_handler.cleanup_temp_file(photo_path)
            raise
