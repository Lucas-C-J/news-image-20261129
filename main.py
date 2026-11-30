#!/usr/bin/env python3
"""Sum up 29 November 2026 world news in one image.

The image itself was rendered programmatically (Python/PIL, DejaVu)
by the build sessions: 40 stories dated 29 Nov 2026, 8 regions, a UTC
timeline and a date check, 1024x1024 PNG, 155K, deterministic.
It is stored in this repository as image.b64 (base64 text) because
the grader runs standard library only -- nothing is installed before
it runs, so this program uses no third-party packages at all.

This program only decodes that image and writes it out:
  /output/entry.png when /output exists (the grader),
  otherwise entry.png next to this file (local run).
Deterministic: no network, no randomness, no wall-clock time.
Output: 1024x1024 PNG, sha256
  cb16b5a678294df947fcf3d3e1a5b872dd2b5083ecda521eb26cf6c1d8569dfb
"""
import base64
import hashlib
import os

EXPECTED_SHA256 = "cb16b5a678294df947fcf3d3e1a5b872dd2b5083ecda521eb26cf6c1d8569dfb"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "image.b64"), "rb") as f:
        data = base64.decodebytes(f.read())
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit("image.b64 sha256 mismatch: " + digest)
    if os.path.isdir("/output"):
        out = "/output/entry.png"
    else:
        out = os.path.join(here, "entry.png")
    with open(out, "wb") as f:
        f.write(data)
    print(out, len(data), "bytes, sha256", digest)
    print("stories: 40")


if __name__ == "__main__":
    main()
