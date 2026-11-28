"""Entry point for the make.fun news-image-20261128 entry.

The finished front page lives in this repository as ``entry.png``
(drawn by ``render.py``). This program places that image where the
competition harness expects it: ``entry.png`` inside the output
directory — ``$MAKEFUN_OUTPUT_DIR`` when set, otherwise ``/output``.

Standard library only, so it runs in the bare container with nothing
installed. The copy is byte for byte, so repeated runs always produce
exactly the same file.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DEST = os.path.join(OUT_DIR, "entry.png")

def main():
    if not os.path.isfile(SOURCE):
        print(f"source image missing: {SOURCE}", file=sys.stderr)
        return 1
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print(f"wrote {DEST} ({os.path.getsize(DEST)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
