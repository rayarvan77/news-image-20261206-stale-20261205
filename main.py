#!/usr/bin/env python3
"""Publish the pre-drawn front page for 6 December 2026.

This entry's image (entry.png, 1024x1024) was drawn in advance with
Pillow from the morning's verified news: the Nasdaq/NYSE Arca 23/5
overnight-trading launch, the Gambia vote count, the Bangkok royal
cremation rehearsal, a Sunday of finals in sport, and three briefs.
This program does no drawing and no network access. It only checks
the shipped image against the competition's caps and copies it to
the output directory, verifying the copy byte for byte.

Usage: python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png)
"""

import hashlib
import os
import shutil
import sys

EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576  # 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def png_dimensions(path):
    """Read width/height from the PNG IHDR chunk (no image library)."""
    with open(path, "rb") as handle:
        header = handle.read(33)
    if len(header) < 33 or header[:8] != PNG_SIGNATURE:
        raise ValueError("not a PNG file: bad signature")
    if header[12:16] != b"IHDR":
        raise ValueError("not a PNG file: missing IHDR chunk")
    width = int.from_bytes(header[16:20], "big")
    height = int.from_bytes(header[20:24], "big")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = os.path.join(out_dir, "entry.png")

    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the {MAX_BYTES} cap",
              file=sys.stderr)
        return 1

    width, height = png_dimensions(source)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print(f"entry.png is {width}x{height}, expected "
              f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}", file=sys.stderr)
        return 1

    expected_hash = sha256_of(source)
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, target)

    if sha256_of(target) != expected_hash:
        print("output copy failed verification", file=sys.stderr)
        return 1
    if os.path.getsize(target) != size:
        print("output copy has the wrong size", file=sys.stderr)
        return 1
    # Re-read the copy's own header: a truncated or corrupted copy
    # must fail here even if its bytes happened to hash the same way.
    copied_width, copied_height = png_dimensions(target)
    if (copied_width, copied_height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("output copy has the wrong dimensions", file=sys.stderr)
        return 1

    print(f"wrote {target} ({width}x{height}, {size} bytes, "
          f"sha256 {expected_hash})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
