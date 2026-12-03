#!/usr/bin/env python3
"""Grader entrypoint: place the rendered poster in the output directory.

The poster itself is built at authoring time (see render.py) and shipped
in the repository under output/entry.png. This program only copies it,
then proves the copy is exact by comparing SHA-256 digests. It uses
nothing but the Python standard library and needs no network.
"""

import hashlib
import os
import pathlib
import shutil
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parent
POSTER = REPO_ROOT / "output" / "entry.png"


def digest(path):
    """SHA-256 of a file, read in 64 KiB chunks."""
    hasher = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(65536)
            if not block:
                break
            hasher.update(block)
    return hasher.hexdigest()


def run():
    target_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", ""))
    if not target_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.png"
    shutil.copyfile(POSTER, target)
    if digest(POSTER) != digest(target):
        print("copy failed: digest mismatch", file=sys.stderr)
        return 1
    print("entry.png copied to %s (sha256 %s)" % (target, digest(target)))
    return 0


if __name__ == "__main__":
    sys.exit(run())
