"""Pytest fixtures."""
import pytest


@pytest.fixture
def sample_image_bytes():
    """Minimal 10x10 RGB PNG (for tests that need valid image bytes)."""
    from PIL import Image
    import io
    img = Image.new("RGB", (10, 10), color="red")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
