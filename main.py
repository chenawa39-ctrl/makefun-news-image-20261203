#!/usr/bin/env python3
"""Deliver the finished front page to the grader's output folder.

The picture is stored in this repository as entry.png. This program
checks that it is really a 1024 by 1024 PNG and then places a copy
where the grader looks for it.
"""
import os, shutil, struct, sys
from pathlib import Path

FOLDER = Path(__file__).resolve().parent
PAGE = FOLDER / "entry.png"
DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = DEST_DIR / "entry.png"
MAGIC = b"\x89PNG\r\n\x1a\n"
PAGE_SIZE = (1024, 1024)


def check_page(path):
    """Stop unless path holds a PNG of the page size."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if head[:8] != MAGIC:
        sys.exit("not a PNG file: " + str(path))
    if head[12:16] != b"IHDR":
        sys.exit("no IHDR chunk: " + str(path))
    found = struct.unpack(">II", head[16:24])
    if found != PAGE_SIZE:
        sys.exit("page is %s, want %s" % (found, PAGE_SIZE))


def run():
    if not PAGE.is_file():
        sys.exit("missing page: " + str(PAGE))
    check_page(PAGE)
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(PAGE, DEST)
    print("page written to " + str(DEST) + " (1024x1024)")


run()
