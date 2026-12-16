#!/usr/bin/env python3
"""Sofa Fluff Denial entry.

Writes the bundled artwork (artwork.png, a 1024x1024 picture of a golden
retriever sitting proudly amid exploded sofa cushion fluff, pretending
nothing happened) to /output/entry.png for the make.fun gate.
"""

import os
import shutil
import struct
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1024 * 1024  # the gate allows at most 1 MiB


def check_artwork(path):
    """Confirm the artwork is a whole 1024x1024 PNG within the size limit."""
    size = os.path.getsize(path)
    if size == 0 or size > MAX_BYTES:
        raise ValueError(f"artwork is {size} bytes, outside the gate limit")
    with open(path, "rb") as handle:
        header = handle.read(24)
    if len(header) < 24 or not header.startswith(PNG_SIGNATURE):
        raise ValueError("artwork is not a PNG file")
    # The IHDR chunk follows the 8-byte signature and 4-byte length + type;
    # width and height are the first two big-endian integers inside it.
    width, height = struct.unpack(">II", header[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"artwork is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return size, width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "artwork.png")
    if not os.path.isfile(source):
        print(f"artwork not found: {source}", file=sys.stderr)
        return 1
    try:
        size, width, height = check_artwork(source)
    except (OSError, ValueError) as error:
        print(f"artwork failed its checks: {error}", file=sys.stderr)
        return 1

    destinations = ["/output/entry.png", os.path.join(here, "output", "entry.png")]
    last_error = None
    for destination in destinations:
        try:
            os.makedirs(os.path.dirname(destination), exist_ok=True)
            shutil.copyfile(source, destination)
            written = os.path.getsize(destination)
            if written != size:
                raise OSError(
                    f"copy to {destination} is {written} bytes, expected {size}"
                )
            print(
                f"done: {destination} ({width}x{height}, {written} bytes) - "
                "one very innocent dog, delivered."
            )
            return 0
        except OSError as error:
            last_error = error
            continue

    print(f"could not write entry image: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
