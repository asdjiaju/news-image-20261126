#!/usr/bin/env python3
"""Entry program for the make.fun 26 November 2026 news-image bounty.

The finished newspaper image ships in this repository as entry.png.
Running this file copies that image to /output/entry.png. It uses
only the Python standard library, touches no network, and always
writes the same bytes, so the grader's two runs agree.
"""
from pathlib import Path
import shutil
import sys

REPO = Path(__file__).resolve().parent
IMAGE = REPO / "entry.png"
TARGET = Path("/output/entry.png")


def copy_entry() -> int:
    if not IMAGE.is_file():
        print("entry.png is missing next to this script", file=sys.stderr)
        return 1
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(IMAGE, TARGET)
    print("wrote", TARGET)
    return 0


if __name__ == "__main__":
    raise SystemExit(copy_entry())
