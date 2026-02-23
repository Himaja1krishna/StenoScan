"""Unit tests for steganography utils."""
import tempfile
from pathlib import Path

import pytest

from app.utils import steganography


def test_hide_and_extract_roundtrip(sample_image_bytes):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        f.write(sample_image_bytes)
        photo_path = f.name
    try:
        data = b"upi://pay?pa=test@okaxis"
        out_path = photo_path + ".out.png"
        steganography.hide_data(photo_path, data, out_path)
        extracted = steganography.extract_data(out_path)
        assert extracted == data
    finally:
        Path(photo_path).unlink(missing_ok=True)
        Path(photo_path + ".out.png").unlink(missing_ok=True)


def test_calculate_capacity(sample_image_bytes):
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as f:
        f.write(sample_image_bytes)
        path = f.name
    try:
        cap = steganography.calculate_capacity(path)
        assert cap >= 0
    finally:
        Path(path).unlink(missing_ok=True)
