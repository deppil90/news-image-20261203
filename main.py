#!/usr/bin/env python3
"""news-image-20261203 entry (Python 3.13, standard library only).

Copies the entry image beside this file to /output/entry.png.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py

The image itself is drawn by render.py (Pillow, run at build time) and
shipped here as entry.png; this program only copies it, so both grader
runs write the same bytes. It also prints the gate's picture limits to
stderr when entry.png is past any of them, so a local run shows it first.
"""
import os
import shutil
import struct
import sys
import zlib

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """(width, height) from a PNG's IHDR, or None when it is not a PNG."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def png_whole(path):
    """True when the file is a whole PNG: every chunk's CRC checks out and
    the data ends exactly at IEND."""
    with open(path, "rb") as f:
        data = f.read()
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        return False
    pos = 8
    while pos + 12 <= len(data):
        ln, typ = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 12 + ln
        if end > len(data):
            return False
        crc_stored, = struct.unpack(">I", data[pos + 8 + ln:end])
        if zlib.crc32(typ + data[pos + 8:pos + 8 + ln]) & 0xFFFFFFFF != crc_stored:
            return False
        pos = end
        if typ == b"IEND":
            return pos == len(data)
    return False


def picture_refusals(path):
    """Each gate limit the picture at `path` is past, one line each."""
    size = os.path.getsize(path)
    dims = png_size(path)
    found = []
    if size > MAX_BYTES:
        found.append(
            f"picture cap: entry.png is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        found.append("picture: entry.png is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})")
    elif dims[0] < 1 or dims[1] < 1:
        found.append(
            f"picture cap: entry.png is {dims[0]}x{dims[1]} pixels (min 1x1)")
    if dims is not None and not png_whole(path):
        found.append("picture: entry.png is not a whole PNG (bad chunk or "
                     "trailing bytes)")
    return found


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    for line in picture_refusals(dest):
        print(line, file=sys.stderr)
    print(f"copied entry.png ({os.path.getsize(dest):,} bytes) to {dest}")


if __name__ == "__main__":
    main()
