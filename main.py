#!/usr/bin/env python3
"""Copy the newspaper front page (entry.png) to the output directory.

The entry image is a pre-rendered 1024x1024 PNG sitting next to this
script. This script only copies it; it does not generate or embed it.
"""
import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")


def validate_png(path):
    """Fail loudly unless path is a PNG of the expected dimensions."""
    with open(path, "rb") as f:
        header = f.read(33)
    if header[:8] != PNG_SIGNATURE:
        print(f"error: {path} is not a PNG file", file=sys.stderr)
        sys.exit(1)
    if header[12:16] != b"IHDR":
        print(f"error: {path} has no IHDR chunk", file=sys.stderr)
        sys.exit(1)
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(
            f"error: {path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}",
            file=sys.stderr,
        )
        sys.exit(1)


def main():
    if not os.path.isfile(SRC):
        print(f"error: {SRC} not found", file=sys.stderr)
        sys.exit(1)
    validate_png(SRC)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"copied {SRC} -> {DST}")


if __name__ == "__main__":
    main()
