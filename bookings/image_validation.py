"""Pure-Python validation for uploaded PNG/JPEG avatars (no Pillow/native DLLs)."""
import struct
import zlib
from django.core.exceptions import ValidationError

MAX_BYTES = 5 * 1024 * 1024
MAX_SIDE = 4096

def _png_dimensions(data):
    if len(data) < 33 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError
    width, height = struct.unpack(">II", data[16:24])
    if zlib.crc32(data[12:29]) & 0xffffffff != struct.unpack(">I", data[29:33])[0]:
        raise ValueError
    if data[24] not in (1, 2, 4, 8, 16) or data[25] not in (0, 2, 3, 4, 6):
        raise ValueError
    if data[-8:-4] != b"IEND":
        raise ValueError
    return width, height

def _jpeg_dimensions(data):
    if len(data) < 4 or data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError
    i = 2
    sof = {0xC0,0xC1,0xC2,0xC3,0xC5,0xC6,0xC7,0xC9,0xCA,0xCB,0xCD,0xCE,0xCF}
    while i < len(data) - 3:
        if data[i] != 0xFF:
            i += 1
            continue
        while i < len(data) and data[i] == 0xFF:
            i += 1
        if i >= len(data):
            break
        marker = data[i]; i += 1
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7 or marker == 0x01:
            continue
        if i + 2 > len(data):
            break
        size = struct.unpack(">H", data[i:i+2])[0]
        if size < 2 or i + size > len(data):
            break
        if marker in sof:
            if size < 7: break
            height, width = struct.unpack(">HH", data[i+3:i+7])
            return width, height
        if marker == 0xDA:
            break
        i += size
    raise ValueError

def validate_profile_photo(upload):
    if upload.size > MAX_BYTES:
        raise ValidationError("Choose an image smaller than 5 MB.")
    data = upload.read(MAX_BYTES + 1)
    upload.seek(0)
    try:
        if data.startswith(b"\x89PNG\r\n\x1a\n"):
            width, height = _png_dimensions(data)
        elif data.startswith(b"\xff\xd8"):
            width, height = _jpeg_dimensions(data)
        else:
            raise ValueError
    except (ValueError, struct.error, IndexError):
        raise ValidationError("Upload a valid JPG or PNG image.")
    if not (1 <= width <= MAX_SIDE and 1 <= height <= MAX_SIDE):
        raise ValidationError("Image dimensions must not exceed 4096 × 4096 pixels.")
