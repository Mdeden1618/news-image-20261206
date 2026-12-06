#!/usr/bin/env python3
"""Salin gambar berita 6 Desember 2026 ke direktori output grader.

Gambarnya sudah jadi dan tersimpan di samping file ini sebagai
image.png. Program ini hanya menyalinnya ke output sebagai entry.png
lalu memeriksa hasil salinannya byte demi byte, supaya dua run
grader menghasilkan file yang sama persis. Hanya memakai
Python standard library.
"""

import hashlib
import os
import sys
from pathlib import Path


def fail(message):
    print("main.py: " + message, file=sys.stderr)
    raise SystemExit(1)


def main():
    here = Path(__file__).resolve().parent
    source = here / "image.png"

    target_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not target_dir and len(sys.argv) > 1:
        target_dir = sys.argv[1]
    if not target_dir:
        target_dir = "/output"
    output = Path(target_dir) / "entry.png"

    try:
        data = source.read_bytes()
    except OSError as exc:
        fail("cannot read " + str(source) + ": " + str(exc))
    if output.parent.exists() and not output.parent.is_dir():
        fail("output path " + str(output.parent) + " is not a directory")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        fail("cannot create output directory " + str(output.parent) + ": " + str(exc))
    try:
        output.write_bytes(data)
    except OSError as exc:
        fail("cannot write " + str(output) + ": " + str(exc))
    try:
        copied = output.read_bytes()
    except OSError as exc:
        fail("cannot read back " + str(output) + ": " + str(exc))

    if hashlib.sha256(copied).hexdigest() != hashlib.sha256(data).hexdigest():
        fail("verification failed: copy differs from " + str(source))

    print(
        "copied "
        + source.name
        + " ("
        + str(len(data))
        + " bytes) to "
        + str(output)
        + " and verified"
    )


if __name__ == "__main__":
    main()
