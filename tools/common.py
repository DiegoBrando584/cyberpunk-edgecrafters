"""Shared utils for EdgeCrafters build script."""
import json, os, uuid, zlib, struct, random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BP = os.path.join(ROOT, "EdgeCrafters_BP")
RP = os.path.join(ROOT, "EdgeCrafters_RP")

def W(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if isinstance(data, (dict, list)):
        data = json.dumps(data, indent=2)
    if isinstance(data, str):
        data = data.encode()
    with open(path, "wb") as f:
        f.write(data)

def png_bytes(w, h, pix):
    raw = b""
    for y in range(h):
        raw += b"\x00" + b"".join(struct.pack("4B", *pix[y * w + x]) for x in range(w))
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xffffffff)
    return (b"\x89PNG\r\n\x1a\n"
            + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
            + chunk(b"IDAT", zlib.compress(raw)) + chunk(b"IEND", b""))

def canvas(w, h, c=(0, 0, 0, 0)):
    return [c] * (w * h)

def rect(img, w, x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(len(img) // w, y1)):
        for x in range(max(0, x0), min(w, x1)):
            img[y * w + x] = c
    return img

def px(img, w, x, y, c):
    if 0 <= x < w and 0 <= y < len(img) // w:
        img[y * w + x] = c
    return img

def circle(img, w, cx, cy, r, c):
    for y in range(max(0, cy - r), cy + r + 1):
        for x in range(max(0, cx - r), cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                px(img, w, x, y, c)
    return img

def save_png(path, w, h, img):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "wb") as f:
        f.write(png_bytes(w, h, img))

def C(r, g, b, a=255):
    return (r, g, b, a)
