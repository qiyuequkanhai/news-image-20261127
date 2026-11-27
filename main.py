#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261127.

Pure Python standard library only. Generates entry.png in this repo's
root directory and copies it to $MAKEFUN_OUTPUT_DIR/entry.png.
Deterministic: no network, no randomness, no timestamps.
Running this script twice produces byte-identical output.
"""

import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    entry = os.path.join(HERE, "entry.png")
    builder = os.path.join(HERE, "tools", "build_image.py")
    rc = subprocess.call([sys.executable, builder, entry])
    if rc != 0:
        return rc

    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(entry, os.path.join(out_dir, "entry.png"))
    print("entry.png -> %s" % os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
