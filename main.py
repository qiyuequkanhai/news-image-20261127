#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261127.

Pure Python standard library only. Generates entry.png directly in
$MAKEFUN_OUTPUT_DIR/entry.png (the grader runs with the repository
read-only, so nothing is written into the repo itself).
Deterministic: no network, no randomness, no timestamps.
Running this script twice produces byte-identical output.
"""

import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    builder = os.path.join(HERE, "tools", "build_image.py")
    rc = subprocess.call(
        [sys.executable, builder, os.path.join(out_dir, "entry.png")])
    if rc != 0:
        return rc

    print("entry.png -> %s" % os.path.join(out_dir, "entry.png"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
