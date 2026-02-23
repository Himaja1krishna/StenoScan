"""Generate scannable QR code from UPI string. Pure function."""
import io
import qrcode


def generate_qr(upi_data: str) -> bytes:
    """Create QR image as PNG bytes (ERROR_CORRECT_H)."""
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(upi_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()
