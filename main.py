"""Write this entry's news image to the grader's output folder.

The image (entry.png, rendered by draw.py at build time) ships in this
repository. This program copies it byte for byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) after
checking the competition gate: a whole PNG of at most 1 MiB and at
most 1024 by 1024 pixels. Standard library only; the source path is
derived from this file, never from the working directory, and two
runs write identical bytes.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

MAX_BYTES = 1024 * 1024
MAX_DIM = 1024
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_dimensions(data):
    """Return (width, height) from a PNG IHDR chunk, or fail."""
    if len(data) < 24 or not data.startswith(PNG_SIGNATURE):
        raise ValueError("entry.png is not a PNG file")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def check_whole_png(data):
    """Walk every PNG chunk, verifying lengths, CRCs and the IEND end."""
    pos = len(PNG_SIGNATURE)
    seen_iend = False
    while pos < len(data):
        if pos + 8 > len(data):
            raise ValueError("entry.png ends inside a chunk header")
        length = struct.unpack(">I", data[pos:pos + 4])[0]
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"entry.png chunk {kind!r} overruns the file")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"entry.png chunk {kind!r} fails its CRC")
        if kind == b"IEND":
            seen_iend = True
            if end != len(data):
                raise ValueError("entry.png has bytes after IEND")
        pos = end
    if not seen_iend:
        raise ValueError("entry.png has no IEND chunk")


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    data = source.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over 1 MiB")
    width, height = png_dimensions(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over 1024x1024")
    check_whole_png(data)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.png").write_bytes(data)
    print(f"wrote entry.png ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
