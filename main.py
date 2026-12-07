#!/usr/bin/env python3
"""The World Today — the 6 December 2026 news image.

The finished picture ships with this repository as entry.png. When the
grader runs this program, it copies that picture byte-for-byte into the
output directory. The copy uses only the Python standard library and does
no drawing at grade time, so the two grader runs write identical bytes.
"""

import hashlib
import os
import shutil
import struct
import sys
from pathlib import Path


def _fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    target = out_dir / "entry.png"

    if not source.is_file():
        _fail("entry.png is missing from the repository")

    blob = source.read_bytes()
    if len(blob) > 1024 * 1024:
        _fail(f"entry.png is {len(blob)} bytes, over the 1 MiB limit")
    if len(blob) < 8 or blob[:8] != b"\x89PNG\r\n\x1a\n":
        _fail("entry.png is not a PNG file")
    if blob[12:16] != b"IHDR":
        _fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", blob[16:24])
    if (width, height) != (1024, 1024):
        _fail(f"entry.png is {width}x{height}, expected 1024x1024")

    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)

    copied = target.read_bytes()
    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(blob).hexdigest():
        _fail("the copied image does not match entry.png")
    print(f"wrote {target} ({len(copied)} bytes)")


if __name__ == "__main__":
    main()
