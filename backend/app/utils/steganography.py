"""LSB steganography: hide and extract data in image pixels. Pure functions only."""
import numpy as np
from PIL import Image

DELIMITER = b"<<STEGO_END>>"


def _img_to_array(image_path: str) -> np.ndarray:
    img = Image.open(image_path).convert("RGB")
    return np.array(img)


def _array_to_img(arr: np.ndarray) -> Image.Image:
    return Image.fromarray(arr.astype(np.uint8), mode="RGB")


def calculate_capacity(image_path: str) -> int:
    """Return max bytes storable in this image (LSB of R,G,B per pixel)."""
    arr = _img_to_array(image_path)
    h, w, _ = arr.shape
    bits = h * w * 3
    return (bits - len(DELIMITER) * 8) // 8


def hide_data(image_path: str, data: bytes, output_path: str) -> None:
    """Encode data into LSB of image and save as PNG."""
    payload = data + DELIMITER
    bits = []
    for b in payload:
        for i in range(8):
            bits.append((b >> (7 - i)) & 1)
    bits = np.array(bits, dtype=np.uint8)

    arr = _img_to_array(image_path)
    h, w, c = arr.shape
    flat = arr.reshape(-1)
    n = len(bits)
    if n > len(flat):
        raise ValueError("Data too large for image capacity")
    flat[:n] = (flat[:n] & 0xFE) | bits
    out_arr = flat.reshape(h, w, c)
    _array_to_img(out_arr).save(output_path, format="PNG")


def extract_data(image_path: str) -> bytes:
    """Read LSB from image and return bytes until delimiter."""
    arr = _img_to_array(image_path)
    flat = (arr.reshape(-1) & 1).astype(np.uint8)
    bits = flat.tolist()
    byte_list = []
    for i in range(0, len(bits), 8):
        if i + 8 > len(bits):
            break
        b = 0
        for j in range(8):
            b = (b << 1) | bits[i + j]
        byte_list.append(b)
    data = bytes(byte_list)
    idx = data.find(DELIMITER)
    if idx == -1:
        raise ValueError("No stego delimiter found; image may not contain hidden data")
    return data[:idx]
