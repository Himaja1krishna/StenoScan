"""Read UPI string from QR code image. Pure function."""
from pyzbar import pyzbar
from PIL import Image


def read_upi_from_image(image_path: str) -> str:
    """Decode QR from image and return UPI string. Raises ValueError if no valid QR."""
    img = Image.open(image_path).convert("RGB")
    decoded = pyzbar.decode(img)
    if not decoded:
        raise ValueError("No QR code found in image")
    data = decoded[0].data
    if isinstance(data, bytes):
        text = data.decode("utf-8", errors="replace")
    else:
        text = str(data)
    text = text.strip()
    if not text or not ("upi://" in text or "upi:" in text):
        raise ValueError("QR code does not contain a valid UPI string")
    return text
