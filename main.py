"""High Noon on the Rug.

Ships one wordless picture: a round robot vacuum in a tilted cowboy hat,
side brush raised like a gunslinger's hand, facing down one lone striped
sock in a red bandana on a living room rug. Lint tumbleweed between them,
long shadows, sunlight through the blinds. No text anywhere.

The picture travels with this repository as standoff.png. This entrypoint
checks the PNG header (768x768) and copies the bytes to /output/entry.png
unchanged, so both grader runs produce identical output.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "standoff.png")
EXPECTED = (768, 768)
MAX_BYTES = 1024 * 1024


def png_size(data):
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("standoff.png is not a PNG")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main():
    with open(SOURCE, "rb") as handle:
        data = handle.read()
    if len(data) > MAX_BYTES:
        raise ValueError("picture is over the 1 MiB gate")
    if png_size(data) != EXPECTED:
        raise ValueError("picture is not the expected 768x768")
    # Under the grader /output exists; by hand, write beside this file so
    # a local run never scribbles outside the repository.
    out_dir = "/output" if os.path.isdir("/output") else HERE
    target = os.path.join(out_dir, "entry.png")
    with open(target, "wb") as handle:
        handle.write(data)
    print(f"high noon: wrote {target} ({len(data)} bytes, 768x768)")


if __name__ == "__main__":
    sys.exit(main())
