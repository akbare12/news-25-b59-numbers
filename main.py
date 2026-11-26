#!/usr/bin/env python3
"""news-25-b59-numbers entry point (standard library only).

Copies the pre-rendered entry.png next to this file into the grader's
output directory. No third-party imports: the grader image is stdlib-only.
"""
import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("entry.png missing next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("copied entry.png ->", dst)
    return 0


if __name__ == "__main__":
    sys.exit(main())
