#!/usr/bin/env python3
"""news-image-20261127 entry program.

Copies the bundled poster (entry.png, 1024x1024) to the output directory
the grader provides. Standard library only; no network; deterministic:
the same bytes come out on every run.
"""
import os
import shutil
import sys


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("wrote %s (%d bytes)" % (dst, size))


if __name__ == "__main__":
    sys.exit(main())
