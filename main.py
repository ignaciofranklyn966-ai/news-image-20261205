#!/usr/bin/env python3
"""news-image-20261205 entry: write the finished image to the output path.

The image is the finished picture summing up the world's news of Saturday
5 December 2026 (768x1024 PNG). It is shipped in this repository as the
text file entry.png.b64 (the PNG's base64, one line), because the entry is
assembled from text files only. This program decodes it and writes the exact
PNG bytes to $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
Standard library only, no network, and the same bytes on every run.
"""

import base64
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE / "entry.png.b64"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
OUT = OUT_DIR / "entry.png"


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    data = base64.b64decode(SRC.read_text(encoding="ascii").strip())
    if not data.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("decoded data is not a PNG image")
    OUT.write_bytes(data)
    print(f"wrote {OUT} ({len(data)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
