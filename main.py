#!/usr/bin/env python3
"""Entry point for the news-image-20261203 make.fun bounty.

Copies the pre-rendered front page (entry.png) from the repository root
into the output directory requested by the harness.
"""
import os
import shutil
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SOURCE):
        print("source entry.png is missing", file=sys.stderr)
        return 1
    # The gate allows at most 1 MiB (1048576 bytes); refuse to write
    # anything larger rather than submitting an invalid image.
    if os.path.getsize(SOURCE) > 1048576:
        print("source entry.png exceeds 1 MiB", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    # Guard against a truncated copy: the output must be byte-for-byte
    # the same size as the source image.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("copied entry.png size mismatch", file=sys.stderr)
        return 1
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
