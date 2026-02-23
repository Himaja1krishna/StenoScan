"""Celery tasks for generate and scan. Call utils and repositories only."""
import tempfile
from pathlib import Path

from app.core.config import settings
from app.repositories.job_repository import JobRepository
from app.utils import file_handler, qr_generator, qr_reader, steganography
from celery import Celery
from redis import Redis

celery_app = Celery(
    "stegoscan",
    broker=settings.CELERY_BROKER_URL,
    backend=settings.CELERY_BROKER_URL,
)
celery_app.conf.task_serializer = "json"
celery_app.conf.result_serializer = "json"
celery_app.conf.accept_content = ["json"]


def _get_job_repo() -> JobRepository:
    redis = Redis(
        host=settings.REDIS_HOST,
        port=settings.REDIS_PORT,
        password=settings.REDIS_PASSWORD,
        decode_responses=False,
    )
    return JobRepository(redis)


@celery_app.task
def generate_task(job_id: str, photo_path: str, qr_path: str) -> None:
    job_repo = _get_job_repo()
    output_path = None
    try:
        job_repo.update_status(job_id, "processing")
        upi_string = qr_reader.read_upi_from_image(qr_path)
        upi_bytes = upi_string.encode("utf-8")
        dest_dir = Path(tempfile.gettempdir()) / "stegoscan"
        dest_dir.mkdir(parents=True, exist_ok=True)
        output_path = str(dest_dir / f"out_{job_id}.png")
        steganography.hide_data(photo_path, upi_bytes, output_path)
        with open(output_path, "rb") as f:
            result_bytes = f.read()
        job_repo.store_result(job_id, result_bytes)
        job_repo.update_status(job_id, "complete")
    except Exception as e:
        job_repo.store_error(job_id, str(e))
    finally:
        file_handler.cleanup_temp_file(photo_path)
        file_handler.cleanup_temp_file(qr_path)
        if output_path:
            Path(output_path).unlink(missing_ok=True)


@celery_app.task
def scan_task(job_id: str, encrypted_path: str) -> None:
    job_repo = _get_job_repo()
    try:
        job_repo.update_status(job_id, "processing")
        upi_bytes = steganography.extract_data(encrypted_path)
        upi_string = upi_bytes.decode("utf-8")
        qr_image_bytes = qr_generator.generate_qr(upi_string)
        job_repo.store_result(job_id, qr_image_bytes)
        job_repo.update_status(job_id, "complete")
    except Exception as e:
        job_repo.store_error(job_id, str(e))
    finally:
        file_handler.cleanup_temp_file(encrypted_path)
