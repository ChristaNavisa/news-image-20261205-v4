"""Copy the pre-rendered front-page PNG to the grader output directory.

The image itself (entry.png, 1024x1024) is rendered offline and bundled
with this entry. At grading time this program only validates the PNG
magic bytes and copies the file to $MAKEFUN_OUTPUT_DIR/entry.png.

Stdlib only. No network access.
"""

import os
import shutil
import sys

# The bundled front-page image, next to this script.
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# Grader output directory (MAKEFUN_OUTPUT_DIR, default /output).
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUT = os.path.join(OUT_DIR, "entry.png")

# PNG signature: 8 magic bytes every valid PNG starts with.
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    with open(SRC, "rb") as f:
        magic = f.read(8)
    if magic != PNG_MAGIC:
        sys.exit("entry.png is not a PNG")
    os.makedirs(OUT_DIR, exist_ok=True)
    # Byte-for-byte copy, so both grading runs write identical bytes.
    shutil.copyfile(SRC, OUT)


if __name__ == "__main__":
    main()
