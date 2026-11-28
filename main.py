#!/usr/bin/env python3
"""The World Today - Friday 27 November 2026.

Graded program for make.fun bounty news-image-20261127.
It writes one image to /output/entry.png by copying the finished
infographic shipped in this repository (entry.png), using only the
Python standard library: no network, no randomness, no clock, so
two runs write exactly the same bytes.

The infographic itself was drawn by build_image.py (Pillow, DejaVu
fonts, fixed strings and layout) and checked by eye before shipping.
"""
import hashlib
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")
MAX_BYTES = 1024 * 1024


def png_size(path):
    """Read width/height from a PNG IHDR chunk (stdlib only)."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("not a PNG file")
    width, height = struct.unpack(">II", header[16:24])
    return width, height


def main():
    if not os.path.isfile(SOURCE):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    width, height = png_size(SOURCE)
    if (width, height) != (1024, 1024):
        print(f"entry.png is {width}x{height}, expected 1024x1024",
              file=sys.stderr)
        return 1
    size = os.path.getsize(SOURCE)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    # Verify the copy byte-for-byte before reporting success.
    src_digest = hashlib.sha256(open(SOURCE, "rb").read()).hexdigest()
    digest = hashlib.sha256(open(DEST, "rb").read()).hexdigest()
    if digest != src_digest:
        print("copy mismatch: destination differs from entry.png",
              file=sys.stderr)
        return 1
    print(f"wrote {DEST} ({width}x{height}, {size} bytes, sha256 {digest})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
