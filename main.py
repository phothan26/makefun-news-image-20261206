#!/usr/bin/env python3
"""THE WORLD - Sunday 6 December 2026 (make.fun news-image-20261206).

Entrypoint: copies the pre-made front page (entry.png, built at build
time with Pillow) into the output directory and verifies it before
exiting. Standard library only. No network, no browser, no randomness,
no timestamps - the output is byte-identical on every run.
"""

import os
import shutil
import struct
import sys

MAX_BYTES = 1048576
WANT_WIDTH = 1024
WANT_HEIGHT = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(path):
    """Return (width, height) from a PNG IHDR chunk, or None."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    size = os.path.getsize(target)
    if size > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB limit"
              % size, file=sys.stderr)
        return 1

    dims = read_png_size(target)
    if dims is None:
        print("error: entry.png is not a valid PNG", file=sys.stderr)
        return 1
    if dims != (WANT_WIDTH, WANT_HEIGHT):
        print("error: entry.png is %dx%d, expected %dx%d"
              % (dims[0], dims[1], WANT_WIDTH, WANT_HEIGHT),
              file=sys.stderr)
        return 1

    print("wrote %s (%dx%d, %d bytes)" % (target, dims[0], dims[1], size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
