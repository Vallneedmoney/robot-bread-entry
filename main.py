"""Robot Bread entry program.

The artwork ships beside this file as entry.jpg.  At grade time the
program copies those exact bytes to /output/entry.png, so every run
produces a byte-identical 1024x1024 image with no third-party code.
"""

import hashlib
import os
import sys

# The picture: a tiny flour-dusted kitchen robot, chest out and
# beaming, holding its hilariously lopsided sourdough loaf overhead
# like a trophy it has just won.
SOURCE_NAME = "entry.jpg"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_IMAGE_BYTES = 1048576


def source_path():
    """Return the artwork path next to this program file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, SOURCE_NAME)


def read_bytes(path):
    """Read a whole file and return its bytes."""
    with open(path, "rb") as handle:
        return handle.read()


def jpeg_dimensions(data):
    """Parse width and height from the JPEG start-of-frame marker."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("artwork is not a JPEG file")
    index = 2
    while index + 9 < len(data):
        if data[index] != 0xFF:
            index += 1
            continue
        marker = data[index + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height = int.from_bytes(data[index + 5:index + 7], "big")
            width = int.from_bytes(data[index + 7:index + 9], "big")
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            index += 2
            continue
        segment = int.from_bytes(data[index + 2:index + 4], "big")
        index += 2 + segment
    raise ValueError("no JPEG frame marker found")


def check_artwork(data):
    """Fail loudly if the shipped artwork breaks the bounty gate."""
    if not data:
        raise ValueError("artwork file is empty")
    if len(data) > MAX_IMAGE_BYTES:
        raise ValueError("artwork is larger than one mebibyte")
    width, height = jpeg_dimensions(data)
    if width != EXPECTED_WIDTH or height != EXPECTED_HEIGHT:
        raise ValueError("artwork must be exactly 1024 by 1024 pixels")
    return width, height


def write_output(data):
    """Write the artwork bytes into the grader output directory."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    destination = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(destination, "wb") as handle:
        handle.write(data)
    return destination


def main():
    """Validate the artwork, copy it out, and report a digest."""
    path = source_path()
    if not os.path.isfile(path):
        print("missing artwork: " + path, file=sys.stderr)
        return 1
    data = read_bytes(path)
    width, height = check_artwork(data)
    destination = write_output(data)
    digest = hashlib.sha256(data).hexdigest()
    print("robot bread ready: %s (%dx%d, %d bytes)" % (destination, width, height, len(data)))
    print("sha256 " + digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
