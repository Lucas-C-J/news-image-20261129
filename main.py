#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

The image was rendered programmatically (Python/PIL, DejaVu)
by the build sessions: 40 stories dated 29 Nov 2026, 8 regions,
a UTC timeline and a date check, 1024x1024 PNG, 155K.
It ships in this repository as the binary file image.png.

This program only copies that file out, using the standard
library only -- nothing is installed before it runs:
  /output/entry.png when /output exists (the grader),
  otherwise entry.png next to this file (local run).
Deterministic: no network, no randomness, no wall-clock time.
Output sha256
  cb16b5a678294df947fcf3d3e1a5b872dd2b5083ecda521eb26cf6c1d8569dfb
"""
import hashlib
import os
import shutil

EXPECTED_SHA256 = "cb16b5a678294df947fcf3d3e1a5b872dd2b5083ecda521eb26cf6c1d8569dfb"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        digest.update(f.read())
    return digest.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "image.png")
    if sha256_of(src) != EXPECTED_SHA256:
        raise SystemExit("image.png sha256 mismatch")
    if os.path.isdir("/output"):
        out = "/output/entry.png"
    else:
        out = os.path.join(here, "entry.png")
    if os.path.abspath(out) != os.path.abspath(src):
        shutil.copyfile(src, out)
    print(out, os.path.getsize(out), "bytes, sha256", EXPECTED_SHA256)
    print("stories: 40")


if __name__ == "__main__":
    main()
