#!/usr/bin/env python3
"""news-image-20261127 entry: 'Friday 27 November 2026'.

The repository ships a pre-rendered entry.png (41 stories, ten regions,
13 drawn scenes). This program's only job is to copy that image, byte for
byte, to the output path the harness names:

  - argv[1], when the harness passes a path, else
  - $MAKEFUN_OUTPUT_DIR, else
  - /output

A path that is a directory (or does not end in .png/.jpg) gets the file
name entry.png appended. Standard library only; no network.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
IMAGE_SUFFIXES = (".png", ".jpg", ".jpeg")


def output_path(argv):
    if len(argv) > 1 and argv[1]:
        target = argv[1]
    else:
        target = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(target) or not target.lower().endswith(IMAGE_SUFFIXES):
        target = os.path.join(target, "entry.png")
    return target


PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
JPEG_SIGNATURE = b"\xff\xd8\xff"


def check_source():
    """Refuse to ship a missing or corrupt image: the gate reads the
    file's first bytes, so verify the signature before copying."""
    with open(SOURCE, "rb") as fh:
        head = fh.read(8)
    if not (head.startswith(PNG_SIGNATURE) or head.startswith(JPEG_SIGNATURE)):
        raise SystemExit(f"entry image {SOURCE} has no PNG/JPEG signature")
    size = os.path.getsize(SOURCE)
    if size == 0 or size > 1_048_576:
        raise SystemExit(f"entry image {SOURCE} is {size} bytes, outside 1..1048576")


def main(argv):
    check_source()
    target = output_path(argv)
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(SOURCE, target)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
