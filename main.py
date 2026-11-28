#!/usr/bin/env python3
"""Deliver the finished front page to the grader.

The 1024 x 1024 collage for Friday 27 November 2026 already lives in
this repository as entry.png. Nothing is drawn at run time: this script
only moves those exact bytes to wherever the judging harness expects
them, so every graded run sees the same file.
"""

import os
import shutil
import sys
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
PICTURE = REPO_DIR / "entry.png"
FILENAME = "entry.png"


def pick_target():
    """Work out the destination path for the picture.

    Priority order:
    1. The first command-line argument. When it names a .png file it is
       used unchanged; any other argument is treated as a folder and the
       picture is placed inside it.
    2. The folder named by MAKEFUN_OUTPUT_DIR.
    3. /output.
    """
    args = sys.argv[1:]
    if args:
        candidate = Path(args[0])
        if candidate.suffix.lower() == ".png":
            return candidate
        return candidate / FILENAME
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / FILENAME


def deliver():
    target = pick_target()
    target.parent.mkdir(parents=True, exist_ok=True)
    # Copying a file onto itself raises, so a destination that already
    # points at the shipped picture is simply left alone.
    if target.resolve() == PICTURE.resolve():
        return
    shutil.copyfile(PICTURE, target)


if __name__ == "__main__":
    deliver()
