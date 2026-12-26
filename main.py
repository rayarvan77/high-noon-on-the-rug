"""Deliver the rug duel exactly as staged.

The artwork beside this script shows the whole joke without a word:
a hat-wearing robot vacuum and one bandana-wearing sock squared off
on a living-room rug, lint drifting between them like a tumbleweed.

Running this file does one deliberately boring job. It inspects the
shipped PNG, confirms it still matches the size the entry was built
around, and copies its bytes unchanged to the grader's output path.
Nothing is re-encoded, so repeated runs stay byte-identical.
"""

import binascii
import os
import struct
import sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
ARTWORK = os.path.join(SCRIPT_DIR, "standoff.png")
WANTED_WIDTH = 768
WANTED_HEIGHT = 768
SIZE_LIMIT = 1024 * 1024  # the gate allows at most 1 MiB
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


class ArtworkProblem(Exception):
    """Raised when the shipped picture fails a sanity check."""


def check_ihdr(payload):
    """Verify the opening IHDR chunk and return (width, height).

    Beyond reading the dimensions, this confirms the first chunk
    really is a 13-byte IHDR and that its stored CRC matches the
    chunk bytes, which catches a truncated or corrupted header
    before anything gets copied to the output.
    """
    # Signature (8) + length (4) + type (4) + data (13) + CRC (4).
    if len(payload) < 33:
        raise ArtworkProblem("standoff.png is too short to hold a PNG header")
    if payload[:8] != PNG_SIGNATURE:
        raise ArtworkProblem("standoff.png does not start with a PNG signature")

    chunk_length = struct.unpack(">I", payload[8:12])[0]
    chunk_type = payload[12:16]
    if chunk_type != b"IHDR" or chunk_length != 13:
        raise ArtworkProblem(
            "first PNG chunk should be a 13-byte IHDR, "
            f"found type {chunk_type!r} with length {chunk_length}"
        )

    stored_crc = struct.unpack(">I", payload[29:33])[0]
    computed_crc = binascii.crc32(payload[12:29]) & 0xFFFFFFFF
    if stored_crc != computed_crc:
        raise ArtworkProblem(
            "IHDR CRC mismatch: header is corrupted "
            f"(stored {stored_crc:#010x}, computed {computed_crc:#010x})"
        )

    width, height = struct.unpack(">II", payload[16:24])
    return width, height


def check_iend(payload):
    """Confirm the file actually ends with the PNG IEND chunk.

    A picture can carry a perfect header yet still be cut short
    during a copy or upload. The closing chunk is always the same
    twelve bytes -- zero length, the letters IEND, and its fixed
    CRC -- so anything else at the tail means the duel arrived
    incomplete and should not be handed over as the entry.
    """
    trailer = b"\x00\x00\x00\x00IEND\xaeB`\x82"
    if not payload.endswith(trailer):
        raise ArtworkProblem(
            "standoff.png does not end with an IEND chunk; "
            "the file looks truncated"
        )


def load_artwork():
    """Read the picture and enforce the entry's size limits."""
    try:
        with open(ARTWORK, "rb") as handle:
            payload = handle.read()
    except OSError as exc:
        raise ArtworkProblem(f"cannot read standoff.png: {exc}") from exc

    if len(payload) > SIZE_LIMIT:
        raise ArtworkProblem(
            f"standoff.png is {len(payload)} bytes, over the 1 MiB limit"
        )

    width, height = check_ihdr(payload)
    check_iend(payload)
    if (width, height) != (WANTED_WIDTH, WANTED_HEIGHT):
        raise ArtworkProblem(
            f"expected a {WANTED_WIDTH}x{WANTED_HEIGHT} picture, "
            f"found {width}x{height}"
        )
    return payload


def choose_destination():
    """Prefer the grader's /output, fall back to this folder locally."""
    if os.path.isdir("/output"):
        return os.path.join("/output", "entry.png")
    return os.path.join(SCRIPT_DIR, "entry.png")


def main():
    try:
        payload = load_artwork()
    except ArtworkProblem as problem:
        print(f"high noon on the rug: {problem}", file=sys.stderr)
        return 1

    destination = choose_destination()
    with open(destination, "wb") as handle:
        handle.write(payload)

    print(
        f"high noon on the rug: {destination} "
        f"({len(payload)} bytes, {WANTED_WIDTH}x{WANTED_HEIGHT}, unchanged)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
