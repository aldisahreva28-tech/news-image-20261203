"""Copy the generated front page into the make.fun output directory.

Reads entry.png from this script's own directory and writes it to
$MAKEFUN_OUTPUT_DIR/entry.png. The source image must exist and must fit
inside the 1 MiB entry limit; the copy is checked afterwards so a truncated
or oversized result is never reported as success. Standard library only,
no network, no clock, no randomness.
"""

import os
import shutil
import sys

MAX_BYTES = 1_048_576
SOURCE_NAME = "entry.png"


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(message):
    print("error: " + message, file=sys.stderr)
    return 1


def check_png_header(path):
    """Return an error string unless the file starts with the PNG magic."""
    with open(path, "rb") as handle:
        head = handle.read(len(PNG_MAGIC))
    if head != PNG_MAGIC:
        return (path + " does not start with the PNG signature; "
                "regenerate it with draw.py")
    return None


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return fail("MAKEFUN_OUTPUT_DIR is not set")

    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if not os.path.isfile(source):
        return fail(source + " does not exist; run draw.py first")

    size = os.path.getsize(source)
    if size > MAX_BYTES:
        return fail(source + " is " + str(size)
                    + " bytes, over the " + str(MAX_BYTES) + " byte limit")

    header_problem = check_png_header(source)
    if header_problem is not None:
        return fail(header_problem)

    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, target)

    final_size = os.path.getsize(target)
    if final_size != size:
        return fail("copied file is " + str(final_size) + " bytes, expected "
                    + str(size) + " bytes")
    if final_size > MAX_BYTES:
        return fail("copied file is " + str(final_size)
                    + " bytes, over the " + str(MAX_BYTES) + " byte limit")

    print("Copied " + source + " (" + str(size) + " bytes) to " + target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
