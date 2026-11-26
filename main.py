#!/usr/bin/env python3
"""make.fun bounty entry: 'Sum up 26 November's world news in one image'.

Writes one image to /output/entry.png. The image is bundled in this
repository as entry.png; this program simply copies it, with no network
access, so two runs always write identical bytes.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
DST = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SRC):
        print("entry.png not found next to main.py", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
