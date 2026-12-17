#!/usr/bin/env python3
"""Copy entry.png to $MAKEFUN_OUTPUT_DIR (or /output) as entry.png.
Stdlib only. Validates the PNG signature and prints the size."""
import os
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    dst = os.path.join(out_dir, "entry.png")

    with open(src, "rb") as f:
        header = f.read(8)
    if header != PNG_SIGNATURE:
        print(f"error: {src} is not a valid PNG", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(src, dst)

    size = os.path.getsize(dst)
    print(f"wrote {dst} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
