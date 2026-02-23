"""Temporary file management. Pure functions only."""
import os
import tempfile
from pathlib import Path

TEMP_DIR_NAME = "stegoscan"


def get_temp_dir() -> Path:
    base = Path(tempfile.gettempdir())
    path = base / TEMP_DIR_NAME
    path.mkdir(parents=True, exist_ok=True)
    return path


def save_temp_file(upload_file) -> str:
    """Save uploaded file to temp dir. Returns path string."""
    dest_dir = get_temp_dir()
    suffix = Path(upload_file.filename or "upload").suffix or ".bin"
    fd, path = tempfile.mkstemp(suffix=suffix, dir=dest_dir)
    os.close(fd)
    with open(path, "wb") as f:
        content = upload_file.file.read()
        f.write(content)
    return str(path)


def cleanup_temp_file(path: str) -> None:
    """Delete file at path. No-op if missing."""
    try:
        os.unlink(path)
    except FileNotFoundError:
        pass


def get_file_size_mb(path: str) -> float:
    """Return file size in MB."""
    size_bytes = os.path.getsize(path)
    return size_bytes / (1024 * 1024)
