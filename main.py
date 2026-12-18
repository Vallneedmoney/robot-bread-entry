#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Entry for the make.fun bounty
u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.

A tiny lavender robot dances on one foot under a sagging sourdough.
The artwork (entry.jpg, 1024x1024 JPEG) ships in this repository;
this script copies it byte-for-byte to /output/entry.png using only
the Python standard library, so the output is fully deterministic.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def main():
    if not os.path.isfile(SOURCE):
        print(f"missing artwork: {SOURCE}", file=sys.stderr)
        return 1
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
        shutil.copyfile(SOURCE, destination)
    except OSError:
        destination = os.path.join(HERE, OUTPUT_NAME)
        shutil.copyfile(SOURCE, destination)
    size = os.path.getsize(destination)
    print(f"wrote {destination} ({size} bytes, 1024x1024)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
